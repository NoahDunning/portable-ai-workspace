#!/usr/bin/env python3
"""Mirror universal skills and global preferences across AI harnesses as plain LF copies."""

from __future__ import annotations

import argparse
import difflib
import hashlib
import sys
from pathlib import Path

VALID_TARGETS = ("antigravity", "claude", "codex")


def _default_repo_root() -> Path:
    candidate = Path(__file__).resolve().parents[2]
    if (candidate / ".agents" / "skills").is_dir():
        return candidate
    return Path.cwd()


def _sha256_upper(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def _validate_skill_name(name: str) -> bool:
    if not name or name in {".", ".."}:
        return False
    if "/" in name or "\\" in name:
        return False
    return Path(name).name == name


def _skill_target_path(home: Path, target: str, skill_name: str) -> Path:
    if target == "antigravity":
        return home / ".gemini" / "config" / "skills" / skill_name / "SKILL.md"
    if target == "claude":
        return home / ".claude" / "skills" / skill_name / "SKILL.md"
    if target == "codex":
        return home / ".agents" / "skills" / skill_name / "SKILL.md"
    raise ValueError(f"Unknown target: {target}")


def _prefs_target_path(home: Path, target: str) -> Path:
    if target == "antigravity":
        return home / ".gemini" / "GEMINI.md"
    if target == "claude":
        return home / ".claude" / "CLAUDE.md"
    if target == "codex":
        return home / ".codex" / "AGENTS.md"
    raise ValueError(f"Unknown target: {target}")


def _has_symlink_in_target_chain(home: Path, target_path: Path) -> bool:
    if target_path.is_symlink():
        return True
    current = target_path.parent
    while current != home and current != current.parent:
        if current.is_symlink():
            return True
        current = current.parent
    return False


def _discover_skills(repo: Path) -> list[str]:
    skills_dir = repo / ".agents" / "skills"
    if not skills_dir.is_dir():
        return []
    found: list[str] = []
    for entry in sorted(skills_dir.iterdir(), key=lambda p: p.name):
        if entry.is_dir() and (entry / "SKILL.md").is_file():
            found.append(entry.name)
    return found


def _parse_targets(raw: str) -> list[str]:
    targets = [part.strip().lower() for part in raw.split(",") if part.strip()]
    if not targets:
        raise ValueError("No targets specified.")
    invalid = [t for t in targets if t not in VALID_TARGETS]
    if invalid:
        raise ValueError(
            f"Unknown target(s): {', '.join(invalid)}. Valid targets: {', '.join(VALID_TARGETS)}"
        )
    # Preserve order while removing duplicates.
    return list(dict.fromkeys(targets))


def _print_unified_diff(
    label: str,
    master_path: Path,
    master_bytes: bytes,
    target_name: str,
    target_path: Path,
    target_bytes: bytes,
) -> None:
    try:
        master_text = master_bytes.decode("utf-8")
        target_text = target_bytes.decode("utf-8")
    except UnicodeDecodeError:
        print(
            f"  (non-UTF-8 byte difference between {target_name} mirror and master; "
            "diff skipped)"
        )
        return

    master_norm = master_text.replace("\r\n", "\n").replace("\r", "\n")
    target_norm = target_text.replace("\r\n", "\n").replace("\r", "\n")
    master_lines = master_norm.removesuffix("\n").split("\n") if master_norm else []
    target_lines = target_norm.removesuffix("\n").split("\n") if target_norm else []
    diff_lines = list(
        difflib.unified_diff(
            target_lines,
            master_lines,
            fromfile=f"mirror:{target_name} ({target_path})",
            tofile=f"master:{label} ({master_path})",
            lineterm="",
        )
    )
    if diff_lines:
        for line in diff_lines:
            print(line)
    else:
        print(
            f"  (line-ending-only difference (CRLF/trailing newline) between "
            f"{target_name} mirror and master)"
        )


def _sync_one_item(
    label: str,
    master_path: Path,
    target_paths: list[tuple[str, Path]],
    home: Path,
    apply: bool,
    show_diff: bool = False,
) -> bool:
    if not master_path.is_file():
        print(f"Error: Master file not found: {master_path}", file=sys.stderr)
        return False
    if master_path.is_symlink():
        print(f"Error: Refusing symlink master file: {master_path}", file=sys.stderr)
        return False

    master_bytes = master_path.read_bytes()
    if b"\r" in master_bytes:
        print(
            f"Error: CRLF detected in master file ({master_path}). Convert to LF first.",
            file=sys.stderr,
        )
        return False

    master_sha = _sha256_upper(master_bytes)
    print(
        f"MASTER  | {label} | {master_path} | Bytes={len(master_bytes)} "
        f"| HasCR=False | Symlink=False | SHA256={master_sha}"
    )

    all_ok = True
    for target_name, target_path in target_paths:
        if _has_symlink_in_target_chain(home, target_path):
            print(
                f"Error: Refusing symlink target ({target_name}): {target_path}",
                file=sys.stderr,
            )
            all_ok = False
            continue
        if target_path.exists() and not target_path.is_file():
            print(
                f"Error: Target exists and is not a regular file ({target_name}): {target_path}",
                file=sys.stderr,
            )
            all_ok = False
            continue

        try:
            if apply:
                target_path.parent.mkdir(parents=True, exist_ok=True)
                target_path.write_bytes(master_bytes)
                written = target_path.read_bytes()
                has_cr = b"\r" in written
                is_link = target_path.is_symlink()
                written_sha = _sha256_upper(written)
                if written != master_bytes or has_cr or is_link:
                    print(
                        f"Error: Post-write verification failed for {target_path}",
                        file=sys.stderr,
                    )
                    all_ok = False
                    continue
                print(
                    f"SYNCED  | {target_name} | {target_path} | Bytes={len(written)} "
                    f"| HasCR={has_cr} | Symlink={is_link} | SHA256={written_sha}"
                )
            else:
                if not target_path.exists():
                    print(f"MISSING | {target_name} | {target_path}")
                    all_ok = False
                    continue
                current = target_path.read_bytes()
                has_cr = b"\r" in current
                is_link = target_path.is_symlink()
                current_sha = _sha256_upper(current)
                if current == master_bytes and not has_cr and not is_link:
                    print(
                        f"OK      | {target_name} | {target_path} | Bytes={len(current)} "
                        f"| HasCR={has_cr} | Symlink={is_link} | SHA256={current_sha}"
                    )
                else:
                    print(
                        f"DRIFT   | {target_name} | {target_path} | Bytes={len(current)} "
                        f"| HasCR={has_cr} | Symlink={is_link} | SHA256={current_sha}"
                    )
                    if show_diff:
                        _print_unified_diff(
                            label,
                            master_path,
                            master_bytes,
                            target_name,
                            target_path,
                            current,
                        )
                    all_ok = False
        except OSError as exc:
            print(
                f"Error: Failed accessing target ({target_name}) {target_path}: {exc}",
                file=sys.stderr,
            )
            all_ok = False

    return all_ok


def _validate_project_dir(raw_project: Path, repo: Path, action: str) -> Path | None:
    expanded = raw_project.expanduser()
    if expanded.is_symlink():
        print(
            f"Error: Refusing symlink project directory: {expanded}",
            file=sys.stderr,
        )
        return None
    if not expanded.is_dir():
        print(
            f"Error: Project directory not found: {expanded}",
            file=sys.stderr,
        )
        return None
    resolved = expanded.resolve()
    if resolved == repo:
        print(
            f"Error: Refusing to {action} template repository against itself ({resolved}).",
            file=sys.stderr,
        )
        return None
    return resolved


def _prune_universal_skills(
    repo: Path,
    project_dir: Path,
    home: Path,
    skill_names: list[str],
    apply: bool,
    show_diff: bool = False,
    force: bool = False,
) -> bool:
    skills_root = project_dir / ".agents" / "skills"
    if _has_symlink_in_target_chain(project_dir, skills_root):
        print(
            f"Error: Refusing symlink project skills path: {skills_root}",
            file=sys.stderr,
        )
        return False

    universal_set = set(_discover_skills(repo))
    if skills_root.is_dir():
        for entry in sorted(skills_root.iterdir(), key=lambda p: p.name):
            if entry.is_dir() and entry.name not in universal_set:
                print(f"KEEP    | project-only | {entry}")

    if apply and not force:
        drifted: list[tuple[str, Path]] = []
        for skill in skill_names:
            target_path = skills_root / skill / "SKILL.md"
            if (
                _has_symlink_in_target_chain(project_dir, target_path)
                or not target_path.is_file()
            ):
                continue
            master = repo / ".agents" / "skills" / skill / "SKILL.md"
            try:
                current = target_path.read_bytes()
                master_bytes = (
                    master.read_bytes()
                    if master.is_file() and not master.is_symlink()
                    else None
                )
            except OSError:
                continue
            if master_bytes is None or current != master_bytes:
                drifted.append((skill, target_path))
        if drifted:
            for skill, target_path in drifted:
                print(
                    f"Error: Refusing to prune drifted universal skill '{skill}' "
                    f"({target_path}). Re-run with --diff to inspect local edits, "
                    "or pass --force to delete anyway.",
                    file=sys.stderr,
                )
            return False

    all_clean = True
    for skill in skill_names:
        master = repo / ".agents" / "skills" / skill / "SKILL.md"
        target_dir = skills_root / skill
        target_path = target_dir / "SKILL.md"
        if _has_symlink_in_target_chain(project_dir, target_path):
            print(
                f"Error: Refusing symlink target (project): {target_path}",
                file=sys.stderr,
            )
            all_clean = False
            continue
        if not target_path.exists():
            print(f"ABSENT  | project | {target_path}")
            continue
        if not target_path.is_file():
            print(
                f"Error: Target exists and is not a regular file (project): {target_path}",
                file=sys.stderr,
            )
            all_clean = False
            continue

        # Refuse to prune a local copy unless all target global mirrors exist.
        installed_globals = [
            target
            for target in VALID_TARGETS
            if not _has_symlink_in_target_chain(
                home, _skill_target_path(home, target, skill)
            )
            and _skill_target_path(home, target, skill).is_file()
        ]
        missing_globals = [t for t in VALID_TARGETS if t not in installed_globals]
        if missing_globals:
            print(
                f"Error: Refusing to prune '{skill}' - missing global mirror(s) "
                f"({','.join(missing_globals)}) under {home}. All "
                f"{len(VALID_TARGETS)} global mirrors ({','.join(VALID_TARGETS)}) "
                "must exist first; run sync_mirrors.py --all --apply.",
                file=sys.stderr,
            )
            all_clean = False
            continue

        try:
            current = target_path.read_bytes()
            current_sha = _sha256_upper(current)
            master_bytes = (
                master.read_bytes()
                if master.is_file() and not master.is_symlink()
                else None
            )
            state = "MATCH" if master_bytes is not None and current == master_bytes else "DRIFT"
            mirrors_label = ",".join(installed_globals)
            if apply:
                if state == "DRIFT" and not force:
                    print(
                        f"Error: Refusing to prune drifted universal skill '{skill}' "
                        f"({target_path}). Re-run with --diff to inspect local edits, "
                        "or pass --force to delete anyway.",
                        file=sys.stderr,
                    )
                    all_clean = False
                    continue
                target_path.unlink()
                if target_path.exists():
                    print(
                        f"Error: Post-delete verification failed for {target_path}",
                        file=sys.stderr,
                    )
                    all_clean = False
                    continue
                if target_dir.is_dir() and not any(target_dir.iterdir()):
                    target_dir.rmdir()
                else:
                    print(f"NOTE    | project | Kept non-empty directory: {target_dir}")
                print(
                    f"PRUNED  | project | {target_path} | State={state} "
                    f"| GlobalMirrors={mirrors_label} | Bytes={len(current)} "
                    f"| SHA256={current_sha}"
                )
            else:
                print(
                    f"PRUNE   | project | {target_path} | State={state} "
                    f"| GlobalMirrors={mirrors_label} | Bytes={len(current)} "
                    f"| SHA256={current_sha}"
                )
                if show_diff and state == "DRIFT" and master_bytes is not None:
                    _print_unified_diff(
                        skill,
                        master,
                        master_bytes,
                        "project",
                        target_path,
                        current,
                    )
                all_clean = False
        except OSError as exc:
            print(
                f"Error: Failed accessing target (project) {target_path}: {exc}",
                file=sys.stderr,
            )
            all_clean = False

    if apply and all_clean:
        try:
            if skills_root.is_dir() and not any(skills_root.iterdir()):
                skills_root.rmdir()
            agents_root = project_dir / ".agents"
            if agents_root.is_dir() and not any(agents_root.iterdir()):
                agents_root.rmdir()
        except OSError as exc:
            print(
                f"Error: Failed cleaning empty .agents directory under {project_dir}: {exc}",
                file=sys.stderr,
            )
            all_clean = False

    return all_clean


def _is_repo_marker_dir(candidate: Path) -> bool:
    return (
        (candidate / ".git").exists()
        or (candidate / "AGENTS.md").is_file()
        or (candidate / ".agents").is_dir()
    )


def _scan_projects_dir(
    repo: Path,
    projects_dir: Path,
    skill_names: list[str],
    show_diff: bool = False,
) -> bool:
    universal_set = set(_discover_skills(repo))
    masters: dict[str, tuple[Path, bytes]] = {}
    for skill in skill_names:
        master_path = repo / ".agents" / "skills" / skill / "SKILL.md"
        if not master_path.is_file():
            print(f"Error: Master file not found: {master_path}", file=sys.stderr)
            return False
        if master_path.is_symlink():
            print(f"Error: Refusing symlink master file: {master_path}", file=sys.stderr)
            return False
        master_bytes = master_path.read_bytes()
        if b"\r" in master_bytes:
            print(
                f"Error: CRLF detected in master file ({master_path}). Convert to LF first.",
                file=sys.stderr,
            )
            return False
        masters[skill] = (master_path, master_bytes)

    rows: list[tuple[str, str, int, int, int, int, int]] = []
    diffs: list[tuple[str, str, Path, bytes, Path, bytes]] = []
    error_notes: list[str] = []

    for child in sorted(projects_dir.iterdir(), key=lambda p: p.name):
        if child.name.startswith("."):
            continue
        if child.is_symlink():
            if child.is_dir() and _is_repo_marker_dir(child):
                rows.append((child.name, "ERROR", 0, 0, 0, 0, 0))
                error_notes.append(f"Refusing symlink sibling repo directory: {child}")
            continue
        if not child.is_dir():
            continue
        if child.resolve() == repo:
            continue
        if not _is_repo_marker_dir(child):
            continue

        skills_root = child / ".agents" / "skills"
        match_count = 0
        drift_count = 0
        missing_count = 0
        pruned_count = 0
        project_only_count = 0
        errors = 0

        if _has_symlink_in_target_chain(child, skills_root):
            errors += 1
            error_notes.append(f"Refusing symlink skills path in {child.name}: {skills_root}")
        elif skills_root.exists() and not skills_root.is_dir():
            errors += 1
            error_notes.append(f"Skills path is not a directory in {child.name}: {skills_root}")
        else:
            if skills_root.is_dir():
                for entry in sorted(skills_root.iterdir(), key=lambda p: p.name):
                    if (
                        entry.is_dir()
                        and not entry.is_symlink()
                        and entry.name not in universal_set
                        and (entry / "SKILL.md").is_file()
                    ):
                        project_only_count += 1

            any_universal_present = any(
                (skills_root / skill / "SKILL.md").exists()
                or _has_symlink_in_target_chain(child, skills_root / skill / "SKILL.md")
                for skill in universal_set
            )

            for skill in skill_names:
                master_path, master_bytes = masters[skill]
                target_path = skills_root / skill / "SKILL.md"
                if _has_symlink_in_target_chain(child, target_path):
                    errors += 1
                    error_notes.append(
                        f"Refusing symlink skill target in {child.name}: {target_path}"
                    )
                    continue
                if not target_path.exists():
                    if any_universal_present:
                        missing_count += 1
                    else:
                        pruned_count += 1
                    continue
                if not target_path.is_file():
                    errors += 1
                    error_notes.append(
                        f"Skill target is not a regular file in {child.name}: {target_path}"
                    )
                    continue
                try:
                    current = target_path.read_bytes()
                except OSError as exc:
                    errors += 1
                    error_notes.append(
                        f"Failed reading target in {child.name} ({target_path}): {exc}"
                    )
                    continue
                if current == master_bytes and b"\r" not in current:
                    match_count += 1
                else:
                    drift_count += 1
                    if show_diff:
                        diffs.append(
                            (child.name, skill, master_path, master_bytes, target_path, current)
                        )

        if errors:
            status = "ERROR"
        elif drift_count:
            status = "DRIFT"
        elif missing_count:
            status = "MISSING"
        elif pruned_count == len(skill_names):
            status = "PRUNED"
        else:
            status = "OK"

        rows.append(
            (
                child.name,
                status,
                match_count,
                drift_count,
                missing_count,
                pruned_count,
                project_only_count,
            )
        )

    if not rows:
        print(f"No sibling repositories found under {projects_dir}.")
        return True

    repo_width = max(len("REPO"), *(len(r[0]) for r in rows))
    header = (
        f"{'REPO':<{repo_width}} | {'STATUS':<7} | {'MATCH':>5} | {'DRIFT':>5} "
        f"| {'MISSING':>7} | {'PRUNED':>6} | {'PROJECT_ONLY':>12}"
    )
    print(header)
    for name, status, match_c, drift_c, miss_c, pruned_c, proj_c in rows:
        print(
            f"{name:<{repo_width}} | {status:<7} | {match_c:>5} | {drift_c:>5} "
            f"| {miss_c:>7} | {pruned_c:>6} | {proj_c:>12}"
        )

    for note in error_notes:
        print(f"Error: {note}", file=sys.stderr)

    for repo_name, skill, master_path, master_bytes, target_path, current in diffs:
        print(f"\nDIFF [{repo_name}] {skill}:")
        _print_unified_diff(
            skill,
            master_path,
            master_bytes,
            f"project:{repo_name}",
            target_path,
            current,
        )

    counts: dict[str, int] = {}
    for row in rows:
        counts[row[1]] = counts.get(row[1], 0) + 1
    summary = ", ".join(
        f"{counts[key]} {key}"
        for key in ("OK", "PRUNED", "MISSING", "DRIFT", "ERROR")
        if counts.get(key)
    )
    print(f"Scanned {len(rows)} repo(s): {summary}.")
    return all(row[1] in {"OK", "PRUNED"} for row in rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Mirror universal .agents/skills/*/SKILL.md files (and optional global "
            "preferences) across Antigravity, Claude Code, and Codex as plain LF copies."
        )
    )
    parser.add_argument(
        "skills",
        nargs="*",
        help="Skill folder name(s) under .agents/skills/ (e.g., verify-work).",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Sync or verify every skill under .agents/skills/*/SKILL.md.",
    )
    parser.add_argument(
        "--prefs",
        type=Path,
        default=None,
        help="Optional path to a canonical global preferences Markdown file to mirror.",
    )
    parser.add_argument(
        "--project",
        type=Path,
        default=None,
        help=(
            "Sync or verify universal skills into a spawned project's "
            ".agents/skills/ without touching project-only skills."
        ),
    )
    parser.add_argument(
        "--prune-universal",
        type=Path,
        default=None,
        help=(
            "Dry-run or remove shadowed universal skill copies from a solo/private "
            "spawned repo after verifying all global mirrors exist."
        ),
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow --prune-universal --apply to delete drifted local universal skills.",
    )
    parser.add_argument(
        "--projects-dir",
        type=Path,
        default=None,
        help=(
            "Read-only batch parity scan across immediate sibling repositories "
            "in the given projects directory."
        ),
    )
    parser.add_argument(
        "--targets",
        default=None,
        help="Comma-separated harness targets (default: antigravity,claude,codex).",
    )
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--apply",
        action="store_true",
        help="Write plain LF copies to targets and verify post-write SHA-256 parity.",
    )
    mode_group.add_argument(
        "--check",
        action="store_true",
        help="Read-only dry-run verification (default when --apply is omitted).",
    )
    parser.add_argument(
        "--diff",
        action="store_true",
        help="Show unified mirror -> master diff on DRIFT during dry-run.",
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Override repository root containing .agents/skills/.",
    )
    parser.add_argument(
        "--home",
        type=Path,
        default=None,
        help="Override user home directory (useful for isolated testing).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    if args.diff and args.apply:
        print("Error: --diff cannot be combined with --apply.", file=sys.stderr)
        return 2

    if args.force and (args.prune_universal is None or not args.apply):
        print(
            "Error: --force can only be used with --prune-universal and --apply.",
            file=sys.stderr,
        )
        return 2

    if args.projects_dir is not None:
        if args.apply or args.force:
            print(
                "Error: --projects-dir is read-only and cannot be combined with --apply or --force.",
                file=sys.stderr,
            )
            return 2
        if args.project is not None or args.prune_universal is not None:
            print(
                "Error: --projects-dir cannot be combined with --project or --prune-universal.",
                file=sys.stderr,
            )
            return 2
        if args.prefs is not None or args.targets is not None:
            print(
                "Error: --projects-dir cannot be combined with --prefs or --targets.",
                file=sys.stderr,
            )
            return 2

    if args.project is not None and args.prune_universal is not None:
        print(
            "Error: --project cannot be combined with --prune-universal.",
            file=sys.stderr,
        )
        return 2

    if args.project is not None or args.prune_universal is not None:
        if args.prefs is not None:
            print(
                "Error: --prefs cannot be combined with --project or --prune-universal.",
                file=sys.stderr,
            )
            return 2
        if args.targets is not None:
            print(
                "Error: --targets cannot be combined with --project or --prune-universal.",
                file=sys.stderr,
            )
            return 2

    if (
        args.prune_universal is None
        and args.projects_dir is None
        and not args.skills
        and not args.all
        and args.prefs is None
    ):
        print(
            "Error: Provide at least one skill name, --all, --prefs <path>, or --projects-dir <path>.",
            file=sys.stderr,
        )
        return 2

    repo = (args.repo or _default_repo_root()).resolve()
    home = (args.home or Path.home()).resolve()

    if args.projects_dir is not None:
        raw_projects = args.projects_dir.expanduser()
        if raw_projects.is_symlink():
            print(
                f"Error: Refusing symlink projects directory: {raw_projects}",
                file=sys.stderr,
            )
            return 2
        if not raw_projects.is_dir():
            print(
                f"Error: Projects directory not found: {raw_projects}",
                file=sys.stderr,
            )
            return 2
        universal_skills = _discover_skills(repo)
        if not universal_skills:
            print(
                f"Error: No skills found under {repo / '.agents' / 'skills'}",
                file=sys.stderr,
            )
            return 1
        universal_set = set(universal_skills)
        skill_names: list[str] = []
        if not args.skills or args.all:
            skill_names.extend(universal_skills)
        for name in args.skills:
            if not _validate_skill_name(name):
                print(f"Error: Invalid skill name: {name}", file=sys.stderr)
                return 2
            if name not in universal_set:
                print(
                    f"Error: Refusing to scan non-universal skill '{name}'. "
                    "Only universal skills present in --repo/.agents/skills/ can be scanned.",
                    file=sys.stderr,
                )
                return 2
            if name not in skill_names:
                skill_names.append(name)
        all_ok = _scan_projects_dir(
            repo, raw_projects.resolve(), skill_names, show_diff=args.diff
        )
        return 0 if all_ok else 1

    if args.prune_universal is not None:
        project_dir = _validate_project_dir(args.prune_universal, repo, "prune")
        if project_dir is None:
            return 2
        universal_skills = _discover_skills(repo)
        if not universal_skills:
            print(
                f"Error: No skills found under {repo / '.agents' / 'skills'}",
                file=sys.stderr,
            )
            return 1
        universal_set = set(universal_skills)
        skill_names: list[str] = []
        if not args.skills or args.all:
            skill_names.extend(universal_skills)
        for name in args.skills:
            if not _validate_skill_name(name):
                print(f"Error: Invalid skill name: {name}", file=sys.stderr)
                return 2
            if name not in universal_set:
                print(
                    f"Error: Refusing to prune non-universal skill '{name}'. "
                    "Only universal skills present in --repo/.agents/skills/ can be pruned.",
                    file=sys.stderr,
                )
                return 2
            if name not in skill_names:
                skill_names.append(name)
        all_ok = _prune_universal_skills(
            repo,
            project_dir,
            home,
            skill_names,
            apply=args.apply,
            show_diff=args.diff,
            force=args.force,
        )
        if not args.apply and not all_ok:
            print(
                "Dry-run found universal skill copies to prune or errors. "
                "Re-run with --apply to remove them."
            )
        return 0 if all_ok else 1

    if args.project is not None:
        project_dir = _validate_project_dir(args.project, repo, "sync")
        if project_dir is None:
            return 2
        skill_names = []
        if args.all:
            skill_names.extend(_discover_skills(repo))
            if not skill_names:
                print(
                    f"Error: No skills found under {repo / '.agents' / 'skills'}",
                    file=sys.stderr,
                )
                return 1
        for name in args.skills:
            if not _validate_skill_name(name):
                print(f"Error: Invalid skill name: {name}", file=sys.stderr)
                return 2
            if name not in skill_names:
                skill_names.append(name)
        all_ok = True
        for skill in skill_names:
            master = repo / ".agents" / "skills" / skill / "SKILL.md"
            target_paths = [
                ("project", project_dir / ".agents" / "skills" / skill / "SKILL.md")
            ]
            if not _sync_one_item(
                skill,
                master,
                target_paths,
                project_dir,
                apply=args.apply,
                show_diff=args.diff,
            ):
                all_ok = False
        if not args.apply and not all_ok:
            print(
                "Dry-run found missing/drifted targets or errors. "
                "Re-run with --apply to sync."
            )
        return 0 if all_ok else 1

    try:
        targets = _parse_targets(
            args.targets if args.targets is not None else ",".join(VALID_TARGETS)
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    skill_names = []
    if args.all:
        skill_names.extend(_discover_skills(repo))
        if not skill_names:
            print(
                f"Error: No skills found under {repo / '.agents' / 'skills'}",
                file=sys.stderr,
            )
            return 1

    for name in args.skills:
        if not _validate_skill_name(name):
            print(f"Error: Invalid skill name: {name}", file=sys.stderr)
            return 2
        if name not in skill_names:
            skill_names.append(name)

    all_ok = True
    for skill in skill_names:
        master = repo / ".agents" / "skills" / skill / "SKILL.md"
        target_paths = [(t, _skill_target_path(home, t, skill)) for t in targets]
        if not _sync_one_item(
            skill, master, target_paths, home, apply=args.apply, show_diff=args.diff
        ):
            all_ok = False

    if args.prefs is not None:
        prefs_master = args.prefs.expanduser()
        target_paths = [(t, _prefs_target_path(home, t)) for t in targets]
        if not _sync_one_item(
            "global-preferences",
            prefs_master,
            target_paths,
            home,
            apply=args.apply,
            show_diff=args.diff,
        ):
            all_ok = False

    if not args.apply and not all_ok:
        print("Dry-run found missing/drifted targets or errors. Re-run with --apply to sync.")

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
