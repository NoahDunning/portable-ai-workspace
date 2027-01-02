#!/usr/bin/env python3
"""Read-only repository hygiene and doc-alignment checker (stdlib only)."""

from __future__ import annotations

import argparse
import datetime
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

AGENTS_MAX_LINES = 120
GITIGNORE_REQUIRED_GROUPS = (
    (".env", (".env", "/.env")),
    ("data/private/", ("data/private/", "data/private/*", "/data/private/", "/data/private/*")),
    ("personal/", ("personal/", "personal/*", "/personal/", "/personal/*")),
)

BINARY_EXTENSIONS = frozenset(
    {
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".webp",
        ".ico",
        ".pdf",
        ".zip",
        ".woff",
        ".woff2",
        ".exe",
        ".dll",
        ".so",
        ".dylib",
        ".pyc",
        ".sqlite",
        ".db",
    }
)

PATH_SCAN_EXTENSIONS = frozenset({".md", ".html", ".yml", ".yaml", ".txt", ".json"})

SKIP_DIR_NAMES = frozenset(
    {".git", "personal", "legacy", "node_modules", ".venv", "__pycache__"}
)

PLACEHOLDER_SEGMENTS = frozenset({"<you>", "<user>", "<username>", "..."})

WIN_USERS_RE = re.compile(
    r"[A-Za-z]:[\\/]Users[\\/]([^\s`\"'|)\\/]+)", re.IGNORECASE
)
MAC_USERS_RE = re.compile(
    r"(?<![A-Za-z]:)(?<![A-Za-z0-9_./\\])/Users/([^\s`\"'|)\\/]+)"
)
FILE_URI_RE = re.compile(r"file:///([A-Za-z0-9_~./][^\s`\"'|)]*)")

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+)(?!`)(?:(?!\n[ \t]*\n).)+?(?<!`)\1", re.DOTALL)
ATX_HEADING_RE = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+[ \t]*)?$")
INLINE_LINK_TEXT_RE = re.compile(r"!?\[([^\]]*)\]\([^)]+\)")
HTML_TAG_RE = re.compile(r"<[^>]+>")
SLUG_STRIP_RE = re.compile(r"[^\w\s-]")
MD_LINK_RE = re.compile(
    r"(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)"
)
DUE_DATE_RE = re.compile(r"Next Review Due:\s*(\d{4}-\d{2}-\d{2})")

SKILL_COUNT_RULES: dict[str, tuple[tuple[str, str], ...]] = {
    "README.md": (
        (r"\b(\d+)\s+built-in playbooks\b", "built-in playbooks"),
        (r"\ball\s+(\d+)\s+skills\b", "all N skills"),
    ),
    "START-HERE.md": (
        (
            r"\b(\d+)\s+zero-dependency,\s+auto-triggering\b",
            "zero-dependency auto-triggering skills",
        ),
    ),
    "guide.html": (
        (r"\b(\d+)\s+Auto-Triggering Skills\b", "Auto-Triggering Skills"),
    ),
    "docs/reference/architecture.md": (
        (r"AGENTS\.md\s*\+\s*(\d+)\s+Skills\b", "Mermaid AGENTS.md + N Skills"),
        (
            r"^##\s+(\d+)\s+Core Auto-Triggering Skills\b",
            "Core Auto-Triggering Skills heading",
        ),
    ),
}

EXTERNAL_SCHEME_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:")


@dataclass(frozen=True)
class Finding:
    severity: str  # "FAIL" or "WARN"
    check: str
    file: str
    message: str


def _default_repo_root() -> Path:
    candidate = Path(__file__).resolve().parents[2]
    if (candidate / "AGENTS.md").is_file():
        return candidate
    return Path.cwd()


def _rel_posix(repo: Path, path: Path) -> str:
    try:
        return path.relative_to(repo).as_posix()
    except ValueError:
        return path.as_posix()


def _discover_files(repo: Path) -> tuple[list[str], set[str]]:
    """Return (relative POSIX paths, relative POSIX paths with Git symlink mode 120000)."""
    git_symlinks: set[str] = set()
    try:
        ls_proc = subprocess.run(
            ["git", "-C", str(repo), "ls-files", "-co", "--exclude-standard", "-z"],
            capture_output=True,
            check=False,
        )
        if ls_proc.returncode == 0:
            raw_files = [
                entry.decode("utf-8", errors="surrogateescape").replace("\\", "/")
                for entry in ls_proc.stdout.split(b"\x00")
                if entry
            ]
            stage_proc = subprocess.run(
                ["git", "-C", str(repo), "ls-files", "-s", "-z"],
                capture_output=True,
                check=False,
            )
            if stage_proc.returncode == 0:
                for entry in stage_proc.stdout.split(b"\x00"):
                    if not entry or b"\t" not in entry:
                        continue
                    meta, path_bytes = entry.split(b"\t", 1)
                    parts = meta.decode("ascii", errors="ignore").split()
                    if parts and parts[0] == "120000":
                        rel = path_bytes.decode(
                            "utf-8", errors="surrogateescape"
                        ).replace("\\", "/")
                        git_symlinks.add(rel)
                return sorted(set(raw_files)), git_symlinks
    except OSError:
        pass

    # Fallback for Download ZIP folders without a .git directory.
    collected: list[str] = []
    for root_str, dirnames, filenames in os.walk(repo):
        root_path = Path(root_str)
        rel_root = root_path.relative_to(repo)
        pruned: list[str] = []
        for d in sorted(dirnames):
            if d in SKIP_DIR_NAMES:
                continue
            if rel_root.parts == ("data",) and d == "private":
                continue
            candidate_dir = root_path / d
            if candidate_dir.is_symlink():
                collected.append((rel_root / d).as_posix())
                continue
            pruned.append(d)
        dirnames[:] = pruned
        for fname in sorted(filenames):
            collected.append((rel_root / fname).as_posix())
    return sorted(collected), git_symlinks


def _is_placeholder_segment(seg: str) -> bool:
    lowered = seg.lower()
    return (
        lowered in PLACEHOLDER_SEGMENTS
        or (lowered.startswith("<") and lowered.endswith(">"))
        or lowered.strip(".") == ""
    )


def _strip_fenced_code(text: str) -> str:
    kept_lines: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                kept_lines.append("")
                continue
            if (
                marker[0] == fence_char
                and len(marker) >= fence_len
                and line.strip() == marker
            ):
                in_fence = False
                kept_lines.append("")
                continue
        kept_lines.append("" if in_fence else line)
    return "\n".join(kept_lines)


def _strip_code_from_markdown(text: str) -> str:
    joined = _strip_fenced_code(text)
    return INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), joined)


def _heading_to_github_slug(heading: str) -> str:
    # Unwrap inline links/tags only outside backticks, matching GitHub slugs.
    parts: list[str] = []
    pos = 0
    for match in INLINE_CODE_RE.finditer(heading):
        outside = INLINE_LINK_TEXT_RE.sub(r"\1", heading[pos : match.start()])
        parts.append(HTML_TAG_RE.sub("", outside))
        delim_len = len(match.group(1))
        parts.append(match.group(0)[delim_len:-delim_len])
        pos = match.end()
    tail = INLINE_LINK_TEXT_RE.sub(r"\1", heading[pos:])
    parts.append(HTML_TAG_RE.sub("", tail))
    plain = SLUG_STRIP_RE.sub("", "".join(parts).strip().lower())
    return re.sub(r"\s", "-", plain)


def _extract_markdown_anchors(text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for line in _strip_fenced_code(text).splitlines():
        match = ATX_HEADING_RE.match(line)
        if not match:
            continue
        base_slug = _heading_to_github_slug(match.group(1))
        if not base_slug:
            continue
        if base_slug not in anchors:
            counts.setdefault(base_slug, 0)
            anchors.add(base_slug)
            continue
        # Mirror github-slugger duplicate disambiguation (-1, -2, ...).
        idx = counts.get(base_slug, 0) + 1
        while f"{base_slug}-{idx}" in anchors:
            idx += 1
        counts[base_slug] = idx
        anchors.add(f"{base_slug}-{idx}")
    return anchors


def _check_agents_length(repo: Path, findings: list[Finding]) -> None:
    agents = repo / "AGENTS.md"
    if not agents.is_file():
        return
    line_count = len(agents.read_text(encoding="utf-8", errors="replace").splitlines())
    if line_count > AGENTS_MAX_LINES:
        findings.append(
            Finding(
                "FAIL",
                "agents-length",
                "AGENTS.md",
                f"AGENTS.md has {line_count} lines (max {AGENTS_MAX_LINES}).",
            )
        )


def _check_claude_pointer(repo: Path, findings: list[Finding]) -> None:
    claude = repo / "CLAUDE.md"
    if not claude.is_file():
        return
    content = claude.read_text(encoding="utf-8", errors="replace").strip()
    if content != "@AGENTS.md":
        findings.append(
            Finding(
                "FAIL",
                "claude-pointer",
                "CLAUDE.md",
                "CLAUDE.md must contain only the 1-line pointer '@AGENTS.md'.",
            )
        )


def _check_gitignore_guardrails(repo: Path, findings: list[Finding]) -> None:
    gitignore = repo / ".gitignore"
    if not gitignore.is_file():
        return
    entries = {
        line.strip()
        for line in gitignore.read_text(encoding="utf-8", errors="replace").splitlines()
        if line.strip() and not line.strip().startswith("#")
    }
    for label, accepted in GITIGNORE_REQUIRED_GROUPS:
        if not any(item in entries for item in accepted):
            findings.append(
                Finding(
                    "FAIL",
                    "gitignore-guardrails",
                    ".gitignore",
                    f"Missing required privacy entry '{label}' in .gitignore.",
                )
            )


def _check_symlinks_and_crlf(
    repo: Path, files: list[str], git_symlinks: set[str], findings: list[Finding]
) -> None:
    seen_symlinks: set[str] = set()
    for rel in sorted(git_symlinks):
        seen_symlinks.add(rel)
        findings.append(
            Finding(
                "FAIL",
                "symlinks",
                rel,
                "Git index mode 120000 symlink detected (use plain files for cross-OS safety).",
            )
        )

    for rel in files:
        if rel in seen_symlinks:
            continue
        path = repo / rel
        if path.is_symlink():
            if rel not in seen_symlinks:
                seen_symlinks.add(rel)
                findings.append(
                    Finding(
                        "FAIL",
                        "symlinks",
                        rel,
                        "Filesystem symlink detected (use plain files for cross-OS safety).",
                    )
                )
            continue
        if not path.is_file():
            continue
        if path.suffix.lower() in BINARY_EXTENSIONS:
            continue
        raw = path.read_bytes()
        if b"\x00" in raw:
            continue
        if b"\r" in raw:
            findings.append(
                Finding(
                    "FAIL",
                    "crlf",
                    rel,
                    "Contains CR/CRLF line endings (use LF only).",
                )
            )


def _check_markdown_links(
    repo: Path, files: list[str], git_symlinks: set[str], findings: list[Finding]
) -> None:
    anchor_cache: dict[Path, set[str]] = {}
    for rel in files:
        if rel in git_symlinks:
            continue
        path = repo / rel
        if path.suffix.lower() != ".md" or path.is_symlink() or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        cleaned = _strip_code_from_markdown(text)
        for match in MD_LINK_RE.finditer(cleaned):
            raw_target = match.group(1).strip()
            lowered = raw_target.lower()
            if (
                not raw_target
                or raw_target.startswith("//")
                or lowered.startswith(EXTERNAL_SCHEME_PREFIXES)
                or "<" in raw_target
                or ">" in raw_target
            ):
                continue
            target_part, has_frag, raw_frag = raw_target.partition("#")
            target_no_frag = target_part.split("?", 1)[0]
            if not target_no_frag:
                if not has_frag or not raw_frag:
                    continue
                resolved = path
            else:
                decoded = unquote(target_no_frag)
                if decoded.startswith("/"):
                    resolved = repo / decoded.lstrip("/")
                else:
                    resolved = path.parent / decoded
                if not resolved.exists():
                    findings.append(
                        Finding(
                            "FAIL",
                            "markdown-links",
                            rel,
                            f"Broken relative link target '{raw_target}'.",
                        )
                    )
                    continue
            if has_frag and raw_frag and resolved.is_file() and resolved.suffix.lower() == ".md":
                cache_key = resolved.resolve()
                if cache_key not in anchor_cache:
                    target_text = (
                        text
                        if cache_key == path.resolve()
                        else resolved.read_text(encoding="utf-8", errors="replace")
                    )
                    anchor_cache[cache_key] = _extract_markdown_anchors(target_text)
                frag = unquote(raw_frag).lower()
                if frag not in anchor_cache[cache_key]:
                    findings.append(
                        Finding(
                            "FAIL",
                            "markdown-links",
                            rel,
                            f"Broken heading anchor target '{raw_target}'.",
                        )
                    )


def _is_placeholder_file_uri(rest: str) -> bool:
    if rest.strip(".") == "" or rest.startswith("<"):
        return True
    parts = [p for p in re.split(r"[\\/]", rest) if p]
    for idx, part in enumerate(parts):
        if part.lower() == "users" and idx + 1 < len(parts):
            return _is_placeholder_segment(parts[idx + 1])
    return False


def _check_local_paths(
    repo: Path, files: list[str], git_symlinks: set[str], findings: list[Finding]
) -> None:
    for rel in files:
        if rel in git_symlinks:
            continue
        path = repo / rel
        if (
            path.suffix.lower() not in PATH_SCAN_EXTENSIONS
            or path.is_symlink()
            or not path.is_file()
        ):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for m in WIN_USERS_RE.finditer(line):
                seg = m.group(1)
                if not _is_placeholder_segment(seg):
                    findings.append(
                        Finding(
                            "FAIL",
                            "local-paths",
                            rel,
                            f"Line {line_no}: leaked local Windows path '{m.group(0)}'.",
                        )
                    )
            for m in MAC_USERS_RE.finditer(line):
                seg = m.group(1)
                if not _is_placeholder_segment(seg):
                    findings.append(
                        Finding(
                            "FAIL",
                            "local-paths",
                            rel,
                            f"Line {line_no}: leaked local macOS path '{m.group(0)}'.",
                        )
                    )
            for m in FILE_URI_RE.finditer(line):
                if _is_placeholder_file_uri(m.group(1)):
                    continue
                findings.append(
                    Finding(
                        "FAIL",
                        "local-paths",
                        rel,
                        f"Line {line_no}: leaked local file URI '{m.group(0)}'.",
                    )
                )


def _is_template_repo(repo: Path) -> bool:
    """Return True only when the repo still has the workspace template structure."""
    return (
        (repo / "START-HERE.md").is_file()
        and (repo / "guide.html").is_file()
        and (repo / "docs" / "reference" / "architecture.md").is_file()
        and (repo / ".agents" / "skills" / "workspace-architect" / "SKILL.md").is_file()
    )


def _check_skill_counts(repo: Path, findings: list[Finding]) -> None:
    if not _is_template_repo(repo):
        return
    skills_dir = repo / ".agents" / "skills"
    if not skills_dir.is_dir():
        return
    actual_count = sum(
        1
        for entry in skills_dir.iterdir()
        if entry.is_dir() and (entry / "SKILL.md").is_file()
    )
    for rel, patterns in SKILL_COUNT_RULES.items():
        target = repo / rel
        if not target.is_file():
            continue
        text = target.read_text(encoding="utf-8", errors="replace")
        for pattern, label in patterns:
            for match in re.finditer(pattern, text, flags=re.MULTILINE):
                stated = int(match.group(1))
                if stated != actual_count:
                    findings.append(
                        Finding(
                            "FAIL",
                            "skill-counts",
                            rel,
                            f"'{label}' states {stated} skills, but {actual_count} exist on disk.",
                        )
                    )


def _check_audit_due_date(
    repo: Path, today: datetime.date, findings: list[Finding]
) -> None:
    if not _is_template_repo(repo):
        return
    architect = repo / ".agents" / "skills" / "workspace-architect" / "SKILL.md"
    if not architect.is_file():
        return
    text = architect.read_text(encoding="utf-8", errors="replace")
    match = DUE_DATE_RE.search(text)
    if not match:
        return
    due_str = match.group(1)
    try:
        due_date = datetime.date.fromisoformat(due_str)
    except ValueError:
        findings.append(
            Finding(
                "FAIL",
                "audit-due-date",
                _rel_posix(repo, architect),
                f"Invalid 'Next Review Due' date '{due_str}'.",
            )
        )
        return
    if due_date < today:
        findings.append(
            Finding(
                "WARN",
                "audit-due-date",
                _rel_posix(repo, architect),
                f"6-Month Anti-Hobbling Audit overdue (due {due_str}, today {today.isoformat()}).",
            )
        )


def _check_no_tracked_handoffs(files: list[str], findings: list[Finding]) -> None:
    for rel in files:
        if "_handoffs" in Path(rel).parts:
            findings.append(
                Finding(
                    "FAIL",
                    "no-tracked-handoffs",
                    rel,
                    "Cross-repo handoffs must live in the non-Git sibling '../_handoffs/<repo>/' directory, never inside a repo's Git tree.",
                )
            )


def run_checks(repo: Path, today: datetime.date) -> tuple[list[Finding], int]:
    files, git_symlinks = _discover_files(repo)
    findings: list[Finding] = []
    _check_agents_length(repo, findings)
    _check_claude_pointer(repo, findings)
    _check_gitignore_guardrails(repo, findings)
    _check_no_tracked_handoffs(files, findings)
    _check_symlinks_and_crlf(repo, files, git_symlinks, findings)
    _check_markdown_links(repo, files, git_symlinks, findings)
    _check_local_paths(repo, files, git_symlinks, findings)
    _check_skill_counts(repo, findings)
    _check_audit_due_date(repo, today, findings)
    return findings, len(files)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Read-only cross-OS repository hygiene and doc-alignment checker."
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Repository root path (auto-detected if omitted).",
    )
    parser.add_argument(
        "--today",
        type=str,
        default=None,
        help="Override current date (YYYY-MM-DD) for Next Review Due checks.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail with exit code 1 when any WARN finding is reported.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    repo = args.repo.resolve() if args.repo is not None else _default_repo_root()
    if not repo.is_dir():
        print(f"Error: repository path does not exist: {repo}", file=sys.stderr)
        return 2

    if args.today is not None:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.today):
            print(
                f"Error: Invalid --today date '{args.today}' (expected YYYY-MM-DD).",
                file=sys.stderr,
            )
            return 2
        try:
            today = datetime.date.fromisoformat(args.today)
        except ValueError:
            print(
                f"Error: Invalid --today date '{args.today}' (expected YYYY-MM-DD).",
                file=sys.stderr,
            )
            return 2
    else:
        today = datetime.date.today()

    findings, file_count = run_checks(repo, today)
    fails = [f for f in findings if f.severity == "FAIL"]
    warns = [f for f in findings if f.severity == "WARN"]

    for item in findings:
        print(f"[{item.severity}] {item.check}: {item.file} - {item.message}")

    if fails:
        status = "FAIL"
        exit_code = 1
    elif warns and args.strict:
        status = "FAIL (strict)"
        exit_code = 1
    elif warns:
        status = "WARN"
        exit_code = 0
    else:
        status = "PASS"
        exit_code = 0

    print(
        f"{status}: scanned {file_count} file(s), "
        f"10 checks ({len(fails)} fail(s), {len(warns)} warn(s))."
    )
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
