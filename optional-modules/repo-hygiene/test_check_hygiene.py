from __future__ import annotations

import io
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

import check_hygiene


def run_cli(argv: list[str]) -> tuple[int, str, str]:
    stdout_buf = io.StringIO()
    stderr_buf = io.StringIO()
    with redirect_stdout(stdout_buf), redirect_stderr(stderr_buf):
        code = check_hygiene.main(argv)
    return code, stdout_buf.getvalue(), stderr_buf.getvalue()


class TestCheckHygiene(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _write(self, rel: str, content: bytes | str) -> Path:
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, str):
            path.write_bytes(content.encode("utf-8"))
        else:
            path.write_bytes(content)
        return path

    def _seed_clean_repo(self) -> None:
        self._write("AGENTS.md", "# Router\n\nThin router.\n")
        self._write("CLAUDE.md", "@AGENTS.md\n")
        self._write(".gitignore", ".env\ndata/private/\npersonal/\n")
        self._write(".agents/skills/alpha/SKILL.md", "---\nname: alpha\n---\n# Alpha\n")
        self._write(
            ".agents/skills/workspace-architect/SKILL.md",
            "---\nname: workspace-architect\n---\n- `Next Review Due: 2027-06-23`\n",
        )
        self._write(
            "README.md",
            "Includes 2 built-in playbooks and all 2 skills.\nSee [Guide](./docs/guide.md#top).\n",
        )
        self._write(
            "START-HERE.md",
            "| `.agents/skills/*/SKILL.md` | 2 zero-dependency, auto-triggering skills |\n",
        )
        self._write(
            "guide.html",
            "<h2>2 Auto-Triggering Skills</h2>\n// Copy prompt buttons with safe file:/// fallback\n"
            'badge: "2 Auto-Triggering Skills",\n',
        )
        self._write(
            "docs/reference/architecture.md",
            "AGENTS.md + 2 Skills\n## 2 Core Auto-Triggering Skills\n",
        )
        self._write("docs/guide.md", "# Guide\n\n## Top\n\n## Section\n")

    def test_clean_minimal_repo_passes(self) -> None:
        self._seed_clean_repo()

        code, out, err = run_cli(
            ["--repo", str(self.repo), "--today", "2026-12-27"]
        )

        self.assertEqual(code, 0, msg=f"stderr={err}\nstdout={out}")
        self.assertIn("PASS", out)
        self.assertNotIn("[FAIL]", out)
        self.assertNotIn("[WARN]", out)

    def test_agents_md_over_120_lines_fails(self) -> None:
        self._seed_clean_repo()
        self._write("AGENTS.md", "".join(f"line {i}\n" for i in range(121)))

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("agents-length", out)

    def test_claude_md_not_pointer_fails(self) -> None:
        self._seed_clean_repo()
        self._write("CLAUDE.md", "@AGENTS.md\nExtra duplicated rule.\n")

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("claude-pointer", out)

    def test_gitignore_missing_guardrails_fails(self) -> None:
        self._seed_clean_repo()
        self._write(".gitignore", ".env\n# data/private/\n")

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("data/private/", out)
        self.assertIn("personal/", out)

        # Wildcard ignore pattern (used so README.md can be negated) passes.
        self._write(".gitignore", ".env\ndata/private/*\n!data/private/README.md\npersonal/*\n")
        code2, out2, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])
        self.assertEqual(code2, 0, msg=out2)

    def test_crlf_text_fails_while_binary_skipped(self) -> None:
        self._seed_clean_repo()
        self._write("notes.md", b"line 1\r\nline 2\r\n")
        self._write("image.png", b"\x89PNG\r\n\x1a\n\x00\x00\r\n")
        self._write("opaque.dat", b"abc\x00def\r\nghi")

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("crlf", out)
        self.assertIn("notes.md", out)
        self.assertNotIn("image.png", out)
        self.assertNotIn("opaque.dat", out)

    def test_symlink_detected_via_is_symlink_mock(self) -> None:
        self._seed_clean_repo()
        target = self.repo / "docs" / "guide.md"
        orig_is_symlink = Path.is_symlink

        def fake_is_symlink(p: Path) -> bool:
            if p == target:
                return True
            return orig_is_symlink(p)

        with mock.patch.object(Path, "is_symlink", autospec=True, side_effect=fake_is_symlink):
            code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("symlinks", out)
        self.assertIn("docs/guide.md", out)

    def test_symlink_detected_via_git_index_mode_120000(self) -> None:
        self._seed_clean_repo()

        def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[bytes]:
            if "-s" in cmd:
                stdout = b"100644 deadbeef 0\tAGENTS.md\x00120000 cafebabe 0\tlink.md\x00"
                return subprocess.CompletedProcess(cmd, 0, stdout=stdout, stderr=b"")
            return subprocess.CompletedProcess(cmd, 0, stdout=b"AGENTS.md\x00link.md\x00", stderr=b"")

        with mock.patch.object(subprocess, "run", side_effect=fake_run):
            code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("symlinks", out)
        self.assertIn("link.md", out)

    def test_markdown_links_validation_and_code_stripping(self) -> None:
        self._seed_clean_repo()
        self._write(
            "docs/links.md",
            "\n".join(
                [
                    "# Local",
                    "",
                    "Valid: [ok](./guide.md#section)",
                    "External: [site](https://example.com)",
                    "Protocol-relative: [cdn](//example.com/a.js)",
                    "Anchor: [jump](#local)",
                    "Inline code: `[text](./missing-inline.md)`",
                    "```markdown",
                    "```yaml",
                    "key: value",
                    "[fenced](./missing-fenced.md)",
                    "```",
                    "Stray ` backtick before paragraph.",
                    "",
                    "Broken: [bad](./does-not-exist.md)",
                    "",
                    "Another ` backtick after paragraph.",
                ]
            )
            + "\n",
        )

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("does-not-exist.md", out)
        self.assertNotIn("cdn", out)
        self.assertNotIn("example.com", out)
        self.assertNotIn("missing-inline.md", out)
        self.assertNotIn("missing-fenced.md", out)

    def test_markdown_heading_anchors_validated(self) -> None:
        self._seed_clean_repo()
        self._write(
            "docs/anchors.md",
            "\n".join(
                [
                    "## 11 Core Auto-Triggering Skills (`.agents/skills/`)",
                    "## Use `<tag>` here",
                    "## Notes",
                    "## Notes",
                    "## Notes-1",
                    "```markdown",
                    "## Fake Heading Inside Fence",
                    "```",
                    "",
                    "Valid cross-file: [ok](./guide.md#top)",
                    "Valid backticks: [ok](#11-core-auto-triggering-skills-agentsskills)",
                    "Valid code tag: [ok](#use-tag-here)",
                    "Valid duplicate: [ok](#notes-1)",
                    "Valid collision: [ok](#notes-1-1)",
                    "Broken cross-file: [bad](./guide.md#missing-section)",
                    "Broken local: [bad](#missing-local)",
                    "Broken fenced: [bad](#fake-heading-inside-fence)",
                ]
            )
            + "\n",
        )

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("./guide.md#missing-section", out)
        self.assertIn("#missing-local", out)
        self.assertIn("#fake-heading-inside-fence", out)
        self.assertNotIn("./guide.md#top", out)
        self.assertNotIn("#11-core-auto-triggering-skills-agentsskills", out)
        self.assertNotIn("#use-tag-here", out)
        self.assertNotIn("#notes-1", out)
        self.assertNotIn("#notes-1-1", out)

    def test_untracked_non_ignored_files_scanned_via_git(self) -> None:
        self._seed_clean_repo()
        self._write("docs/untracked.md", b"line 1\r\nC:\\Users\\alice\\secret\n")
        seen_cmds: list[list[str]] = []

        def fake_run(cmd: list[str], **kwargs: object) -> subprocess.CompletedProcess[bytes]:
            seen_cmds.append(cmd)
            if "-s" in cmd:
                stdout = b"100644 deadbeef 0\tAGENTS.md\x00"
                return subprocess.CompletedProcess(cmd, 0, stdout=stdout, stderr=b"")
            stdout = b"AGENTS.md\x00docs/untracked.md\x00"
            return subprocess.CompletedProcess(cmd, 0, stdout=stdout, stderr=b"")

        with mock.patch.object(subprocess, "run", side_effect=fake_run):
            code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertTrue(
            any("-co" in cmd and "--exclude-standard" in cmd for cmd in seen_cmds),
            msg=f"Expected git ls-files -co --exclude-standard, saw {seen_cmds}",
        )
        self.assertIn("docs/untracked.md", out)
        self.assertIn("crlf", out)
        self.assertIn("local-paths", out)

    def test_local_paths_flagged_and_placeholders_allowed(self) -> None:
        self._seed_clean_repo()
        self._write(
            "docs/placeholders.md",
            "\n".join(
                [
                    "Example 1: `C:\\Users\\<you>\\Projects\\`",
                    "Example 2: `C:\\Users\\...`",
                    "Example 3: `/Users/...`",
                    "Example 4: bare `file:///` mention",
                    "Example 5: `file:///C:/Users/<you>/proj` and `file:///Users/...`",
                ]
            )
            + "\n",
        )
        self._write(
            "docs/leaks.md",
            "\n".join(
                [
                    "Leak win backslash: `C:\\Users\\alice\\proj`",
                    "Leak win dot-user: C:\\Users\\.hidden\\proj",
                    "Leak win slash: C:/Users/bob/proj",
                    "Leak mac: /Users/carol/proj",
                    "Leak uri: file:///C:/Users/alice/a.md",
                ]
            )
            + "\n",
        )

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertNotIn("placeholders.md", out)
        self.assertIn("alice", out)
        self.assertIn(".hidden", out)
        self.assertIn("bob", out)
        self.assertIn("carol", out)
        self.assertIn("file:///C:/Users/alice/a.md", out)

    def test_skill_count_mismatch_fails_and_spawned_repo_skips(self) -> None:
        self._seed_clean_repo()
        self._write("README.md", "Includes 9 built-in playbooks.\n")

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("skill-counts", out)

        # Spawned repo without template docs passes cleanly.
        (self.repo / "guide.html").unlink()
        (self.repo / "START-HERE.md").unlink()
        (self.repo / "docs/reference/architecture.md").unlink()
        self._write("README.md", "# My Custom App\nNo template count phrases.\n")

        code2, out2, err2 = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])
        self.assertEqual(code2, 0, msg=f"stderr={err2}\nstdout={out2}")

    def test_overdue_next_review_due_warns_and_strict_fails(self) -> None:
        self._seed_clean_repo()

        code_warn, out_warn, _ = run_cli(
            ["--repo", str(self.repo), "--today", "2027-07-01"]
        )
        self.assertEqual(code_warn, 0, msg=out_warn)
        self.assertIn("[WARN]", out_warn)
        self.assertIn("audit-due-date", out_warn)

        code_strict, out_strict, _ = run_cli(
            ["--repo", str(self.repo), "--today", "2027-07-01", "--strict"]
        )
        self.assertEqual(code_strict, 1, msg=out_strict)
        self.assertIn("audit-due-date", out_strict)

    def test_pruned_repo_with_project_only_skill_skips_skill_counts(self) -> None:
        self._seed_clean_repo()
        # Remove universal template skills while keeping a project-only skill and template architecture.md.
        (self.repo / ".agents/skills/alpha/SKILL.md").unlink()
        (self.repo / ".agents/skills/alpha").rmdir()
        (self.repo / ".agents/skills/workspace-architect/SKILL.md").unlink()
        (self.repo / ".agents/skills/workspace-architect").rmdir()
        self._write(
            ".agents/skills/my-app-skill/SKILL.md",
            "---\nname: my-app-skill\n---\n# My App\n",
        )

        code, out, err = run_cli(
            ["--repo", str(self.repo), "--today", "2026-12-27", "--strict"]
        )
        self.assertEqual(code, 0, msg=f"stderr={err}\nstdout={out}")
        self.assertNotIn("skill-counts", out)

    def test_spawned_repo_skips_template_audit_due_date(self) -> None:
        self._seed_clean_repo()
        # Simulate a spawned app repo that removed template front-door files but kept local skills.
        (self.repo / "START-HERE.md").unlink()
        (self.repo / "guide.html").unlink()
        self._write("README.md", "# Spawned App\n")

        code, out, err = run_cli(
            ["--repo", str(self.repo), "--today", "2027-07-01", "--strict"]
        )
        self.assertEqual(code, 0, msg=f"stderr={err}\nstdout={out}")
        self.assertNotIn("audit-due-date", out)

    def test_fallback_skips_private_and_cache_dirs(self) -> None:
        self._seed_clean_repo()
        for rel in (
            "personal/secret.md",
            "legacy/old.md",
            "data/private/real.md",
            "node_modules/pkg/readme.md",
            ".venv/lib/note.md",
            "__pycache__/junk.md",
        ):
            self._write(rel, b"line\r\nC:\\Users\\alice\\secret\n")

        code, out, err = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])
        self.assertEqual(code, 0, msg=f"stderr={err}\nstdout={out}")

    def test_tracked_handoffs_dir_inside_repo_fails(self) -> None:
        self._seed_clean_repo()
        self._write("_handoffs/demo-repo/note.md", "# Stranded handoff\n")

        code, out, _ = run_cli(["--repo", str(self.repo), "--today", "2026-12-27"])

        self.assertEqual(code, 1)
        self.assertIn("no-tracked-handoffs", out)
        self.assertIn("_handoffs/demo-repo/note.md", out)

    def test_invalid_today_and_missing_repo_return_exit_2(self) -> None:
        self._seed_clean_repo()

        for bad_date in ("not-a-date", "20261227", "2026-W52-7"):
            code, _, err = run_cli(["--repo", str(self.repo), "--today", bad_date])
            self.assertEqual(code, 2, msg=bad_date)
            self.assertIn("Invalid --today", err)

        code_missing, _, err_missing = run_cli(["--repo", str(self.repo / "nope")])
        self.assertEqual(code_missing, 2)
        self.assertIn("does not exist", err_missing)


if __name__ == "__main__":
    unittest.main()
