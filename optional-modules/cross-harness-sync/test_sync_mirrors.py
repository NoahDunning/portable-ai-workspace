from __future__ import annotations

import hashlib
import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

import sync_mirrors


def run_cli(argv: list[str]) -> tuple[int, str, str]:
    stdout_buf = io.StringIO()
    stderr_buf = io.StringIO()
    with redirect_stdout(stdout_buf), redirect_stderr(stderr_buf):
        code = sync_mirrors.main(argv)
    return code, stdout_buf.getvalue(), stderr_buf.getvalue()


class TestSyncMirrors(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.repo = self.root / "repo"
        self.home = self.root / "home"
        self.repo.mkdir()
        self.home.mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _write_skill(self, name: str, content: bytes) -> Path:
        skill_path = self.repo / ".agents" / "skills" / name / "SKILL.md"
        skill_path.parent.mkdir(parents=True, exist_ok=True)
        skill_path.write_bytes(content)
        return skill_path

    def test_dry_run_default_reports_missing_and_writes_nothing(self) -> None:
        self._write_skill("verify-work", b"---\nname: verify-work\n---\n")

        code, out, _ = run_cli(
            ["verify-work", "--repo", str(self.repo), "--home", str(self.home)]
        )

        self.assertEqual(code, 1)
        self.assertIn("MISSING", out)
        self.assertEqual(list(self.home.rglob("*")), [])

    def test_apply_copies_plain_lf_and_verifies_parity(self) -> None:
        payload = b"---\nname: verify-work\n---\n# Verify\n"
        expected_sha = hashlib.sha256(payload).hexdigest().upper()
        self._write_skill("verify-work", payload)

        code, out, err = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )

        self.assertEqual(code, 0, msg=f"stderr={err}\nstdout={out}")
        self.assertIn(expected_sha, out)
        self.assertIn("HasCR=False", out)
        self.assertIn("Symlink=False", out)

        targets = [
            self.home / ".gemini" / "config" / "skills" / "verify-work" / "SKILL.md",
            self.home / ".claude" / "skills" / "verify-work" / "SKILL.md",
            self.home / ".agents" / "skills" / "verify-work" / "SKILL.md",
        ]
        for target in targets:
            self.assertTrue(target.is_file(), f"Missing target: {target}")
            self.assertEqual(target.read_bytes(), payload)

        check_code, check_out, _ = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--check",
            ]
        )
        self.assertEqual(check_code, 0)
        self.assertIn("OK", check_out)

    def test_all_discovers_and_syncs_all_skills(self) -> None:
        self._write_skill("alpha", b"# Alpha\n")
        self._write_skill("beta", b"# Beta\n")

        code, out, err = run_cli(
            ["--all", "--repo", str(self.repo), "--home", str(self.home), "--apply"]
        )

        self.assertEqual(code, 0, msg=f"stderr={err}\nstdout={out}")
        for skill in ("alpha", "beta"):
            for rel in (
                Path(".gemini/config/skills") / skill / "SKILL.md",
                Path(".claude/skills") / skill / "SKILL.md",
                Path(".agents/skills") / skill / "SKILL.md",
            ):
                self.assertTrue((self.home / rel).is_file())

    def test_prefs_syncs_global_preferences_to_three_harnesses(self) -> None:
        prefs_file = self.root / "global-preferences.md"
        payload = b"# Global Prefs\nLine 2\n"
        prefs_file.write_bytes(payload)

        code, out, err = run_cli(
            [
                "--prefs",
                str(prefs_file),
                "--home",
                str(self.home),
                "--apply",
            ]
        )

        self.assertEqual(code, 0, msg=f"stderr={err}\nstdout={out}")
        for rel in (
            Path(".gemini/GEMINI.md"),
            Path(".claude/CLAUDE.md"),
            Path(".codex/AGENTS.md"),
        ):
            target = self.home / rel
            self.assertTrue(target.is_file())
            self.assertEqual(target.read_bytes(), payload)

    def test_targets_filter_limits_written_harnesses(self) -> None:
        self._write_skill("verify-work", b"# Verify\n")

        code, _, err = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "antigravity,claude",
                "--apply",
            ]
        )

        self.assertEqual(code, 0, msg=err)
        self.assertTrue(
            (self.home / ".gemini/config/skills/verify-work/SKILL.md").is_file()
        )
        self.assertTrue((self.home / ".claude/skills/verify-work/SKILL.md").is_file())
        self.assertFalse((self.home / ".agents/skills/verify-work/SKILL.md").exists())

        bad_code, _, bad_err = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "unknown-tool",
            ]
        )
        self.assertNotEqual(bad_code, 0)
        self.assertIn("unknown-tool", bad_err)

    def test_rejects_crlf_in_master_and_writes_nothing(self) -> None:
        self._write_skill("verify-work", b"# Verify\r\nLine 2\r\n")

        code, _, err = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )

        self.assertNotEqual(code, 0)
        self.assertIn("CRLF", err)
        self.assertEqual(list(self.home.rglob("*")), [])

    def test_refuses_to_overwrite_symlink_target(self) -> None:
        self._write_skill("verify-work", b"# Verify\n")
        claude_target = self.home / ".claude" / "skills" / "verify-work" / "SKILL.md"
        claude_target.parent.mkdir(parents=True, exist_ok=True)
        claude_target.write_bytes(b"# Original\n")

        real_is_symlink = Path.is_symlink

        def fake_is_symlink(path_obj: Path) -> bool:
            if path_obj == claude_target:
                return True
            return real_is_symlink(path_obj)

        with mock.patch.object(Path, "is_symlink", autospec=True, side_effect=fake_is_symlink):
            code, _, err = run_cli(
                [
                    "verify-work",
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                    "--targets",
                    "claude",
                    "--apply",
                ]
            )

        self.assertNotEqual(code, 0)
        self.assertIn("symlink", err.lower())
        self.assertEqual(claude_target.read_bytes(), b"# Original\n")

    def test_rejects_path_traversal_skill_name(self) -> None:
        for bad_name in ("../escape", "foo/bar", r"foo\bar", "."):
            code, _, err = run_cli(
                [bad_name, "--repo", str(self.repo), "--home", str(self.home), "--apply"]
            )
            self.assertNotEqual(code, 0)
            self.assertIn("Invalid skill name", err)

    def test_requires_source_and_rejects_check_with_apply(self) -> None:
        code_empty, _, _ = run_cli(["--repo", str(self.repo), "--home", str(self.home)])
        self.assertNotEqual(code_empty, 0)

        self._write_skill("verify-work", b"# Verify\n")
        code_conflict, _, _ = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--check",
                "--apply",
            ]
        )
        self.assertNotEqual(code_conflict, 0)

    def test_dry_run_reports_drift_and_handles_os_error_gracefully(self) -> None:
        self._write_skill("verify-work", b"# New Version\n")
        claude_target = self.home / ".claude" / "skills" / "verify-work" / "SKILL.md"
        claude_target.parent.mkdir(parents=True, exist_ok=True)
        claude_target.write_bytes(b"# Old Version\n")

        code, out, _ = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "claude",
            ]
        )
        self.assertEqual(code, 1)
        self.assertIn("DRIFT", out)

        with mock.patch.object(
            Path, "read_bytes", side_effect=[b"# New Version\n", PermissionError("denied")]
        ):
            err_code, _, err_out = run_cli(
                [
                    "verify-work",
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                    "--targets",
                    "claude",
                ]
            )
        self.assertEqual(err_code, 1)
        self.assertIn("Failed accessing target", err_out)

    def test_diff_shows_unified_delta_on_drift_and_writes_nothing(self) -> None:
        self._write_skill("verify-work", b"# Verify\nMaster line\n")
        claude_target = self.home / ".claude" / "skills" / "verify-work" / "SKILL.md"
        claude_target.parent.mkdir(parents=True, exist_ok=True)
        claude_target.write_bytes(b"# Verify\nMirror ahead line\n")

        code, out, err = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "claude",
                "--diff",
            ]
        )

        self.assertEqual(code, 1, msg=f"stderr={err}\nstdout={out}")
        self.assertIn("DRIFT", out)
        self.assertIn("--- mirror:claude", out)
        self.assertIn("+++ master:verify-work", out)
        self.assertIn("-Mirror ahead line", out)
        self.assertIn("+Master line", out)
        self.assertEqual(claude_target.read_bytes(), b"# Verify\nMirror ahead line\n")

    def test_diff_handles_crlf_only_drift_cleanly(self) -> None:
        self._write_skill("verify-work", b"# Verify\nLine 2\n")
        claude_target = self.home / ".claude" / "skills" / "verify-work" / "SKILL.md"
        claude_target.parent.mkdir(parents=True, exist_ok=True)
        claude_target.write_bytes(b"# Verify\r\nLine 2\r\n")

        code, out, _ = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "claude",
                "--diff",
            ]
        )

        self.assertEqual(code, 1)
        self.assertIn("DRIFT", out)
        self.assertIn("line-ending-only", out.lower())

    def test_diff_omits_hunks_on_ok_or_missing_and_rejects_apply(self) -> None:
        self._write_skill("verify-work", b"# Verify\n")
        claude_target = self.home / ".claude" / "skills" / "verify-work" / "SKILL.md"
        claude_target.parent.mkdir(parents=True, exist_ok=True)
        claude_target.write_bytes(b"# Verify\n")

        ok_code, ok_out, _ = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "claude",
                "--check",
                "--diff",
            ]
        )
        self.assertEqual(ok_code, 0)
        self.assertIn("OK", ok_out)
        self.assertNotIn("--- mirror:", ok_out)
        self.assertNotIn("line-ending-only", ok_out.lower())

        miss_code, miss_out, _ = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "codex",
                "--diff",
            ]
        )
        self.assertEqual(miss_code, 1)
        self.assertIn("MISSING", miss_out)
        self.assertNotIn("--- mirror:", miss_out)
        self.assertNotIn("line-ending-only", miss_out.lower())

        conflict_code, _, conflict_err = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "codex",
                "--diff",
                "--apply",
            ]
        )
        self.assertEqual(conflict_code, 2)
        self.assertIn("--diff", conflict_err)
        self.assertFalse(
            (self.home / ".agents" / "skills" / "verify-work" / "SKILL.md").exists()
        )

    def test_diff_reports_non_utf8_drift_without_mislabeling_line_endings(self) -> None:
        self._write_skill("verify-work", b"# Verify\nClean UTF-8\n")
        claude_target = self.home / ".claude" / "skills" / "verify-work" / "SKILL.md"
        claude_target.parent.mkdir(parents=True, exist_ok=True)
        claude_target.write_bytes(b"# Verify\n\x92\n")

        code, out, _ = run_cli(
            [
                "verify-work",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--targets",
                "claude",
                "--diff",
            ]
        )

        self.assertEqual(code, 1)
        self.assertIn("DRIFT", out)
        self.assertIn("non-utf-8", out.lower())
        self.assertNotIn("line-ending-only", out.lower())

    def _write_project_skill(self, project: Path, name: str, content: bytes) -> Path:
        skill_path = project / ".agents" / "skills" / name / "SKILL.md"
        skill_path.parent.mkdir(parents=True, exist_ok=True)
        skill_path.write_bytes(content)
        return skill_path

    def test_project_sync_dry_run_and_apply_preserves_project_only_skills(self) -> None:
        alpha_master = b"# Alpha\nNew master line\n"
        beta_master = b"# Beta\n"
        custom_payload = b"# Custom App Skill\n"
        self._write_skill("alpha", alpha_master)
        self._write_skill("beta", beta_master)

        project = self.root / "project"
        alpha_proj = self._write_project_skill(project, "alpha", b"# Alpha\nOld line\n")
        beta_proj = project / ".agents" / "skills" / "beta" / "SKILL.md"
        custom_proj = self._write_project_skill(
            project, "custom-app-skill", custom_payload
        )

        dry_code, dry_out, dry_err = run_cli(
            [
                "--all",
                "--project",
                str(project),
                "--repo",
                str(self.repo),
                "--diff",
            ]
        )
        self.assertEqual(dry_code, 1, msg=f"stderr={dry_err}\nstdout={dry_out}")
        self.assertIn("DRIFT", dry_out)
        self.assertIn("MISSING", dry_out)
        self.assertIn("-Old line", dry_out)
        self.assertIn("+New master line", dry_out)
        self.assertEqual(alpha_proj.read_bytes(), b"# Alpha\nOld line\n")
        self.assertFalse(beta_proj.exists())
        self.assertEqual(custom_proj.read_bytes(), custom_payload)

        apply_code, apply_out, apply_err = run_cli(
            [
                "--all",
                "--project",
                str(project),
                "--repo",
                str(self.repo),
                "--apply",
            ]
        )
        self.assertEqual(apply_code, 0, msg=f"stderr={apply_err}\nstdout={apply_out}")
        self.assertEqual(alpha_proj.read_bytes(), alpha_master)
        self.assertEqual(beta_proj.read_bytes(), beta_master)
        self.assertEqual(custom_proj.read_bytes(), custom_payload)
        self.assertIn(hashlib.sha256(alpha_master).hexdigest().upper(), apply_out)
        self.assertIn(hashlib.sha256(beta_master).hexdigest().upper(), apply_out)

        check_code, check_out, _ = run_cli(
            [
                "--all",
                "--project",
                str(project),
                "--repo",
                str(self.repo),
                "--check",
            ]
        )
        self.assertEqual(check_code, 0)
        self.assertIn("OK", check_out)

    def test_project_sync_rejects_self_prefs_targets_and_symlinks(self) -> None:
        self._write_skill("alpha", b"# Alpha\n")
        project = self.root / "project"
        alpha_proj = self._write_project_skill(project, "alpha", b"# Original\n")
        prefs_file = self.root / "global-preferences.md"
        prefs_file.write_bytes(b"# Prefs\n")
        missing_dir = self.root / "does-not-exist"

        self_code, _, self_err = run_cli(
            [
                "--all",
                "--project",
                str(self.repo),
                "--repo",
                str(self.repo),
            ]
        )
        self.assertEqual(self_code, 2)
        self.assertIn("template repository", self_err.lower())

        prefs_code, _, prefs_err = run_cli(
            [
                "--all",
                "--project",
                str(project),
                "--prefs",
                str(prefs_file),
                "--repo",
                str(self.repo),
            ]
        )
        self.assertEqual(prefs_code, 2)
        self.assertIn("--prefs", prefs_err)

        targets_code, _, targets_err = run_cli(
            [
                "--all",
                "--project",
                str(project),
                "--targets",
                "claude",
                "--repo",
                str(self.repo),
            ]
        )
        self.assertEqual(targets_code, 2)
        self.assertIn("--targets", targets_err)

        missing_code, _, _ = run_cli(
            [
                "--all",
                "--project",
                str(missing_dir),
                "--repo",
                str(self.repo),
            ]
        )
        self.assertEqual(missing_code, 2)

        real_is_symlink = Path.is_symlink

        def fake_dir_symlink(path_obj: Path) -> bool:
            if path_obj == project:
                return True
            return real_is_symlink(path_obj)

        with mock.patch.object(
            Path, "is_symlink", autospec=True, side_effect=fake_dir_symlink
        ):
            sym_dir_code, _, sym_dir_err = run_cli(
                [
                    "--all",
                    "--project",
                    str(project),
                    "--repo",
                    str(self.repo),
                    "--apply",
                ]
            )
        self.assertEqual(sym_dir_code, 2)
        self.assertIn("symlink", sym_dir_err.lower())
        self.assertEqual(alpha_proj.read_bytes(), b"# Original\n")

        def fake_file_symlink(path_obj: Path) -> bool:
            if path_obj == alpha_proj:
                return True
            return real_is_symlink(path_obj)

        with mock.patch.object(
            Path, "is_symlink", autospec=True, side_effect=fake_file_symlink
        ):
            sym_file_code, _, sym_file_err = run_cli(
                [
                    "--all",
                    "--project",
                    str(project),
                    "--repo",
                    str(self.repo),
                    "--apply",
                ]
            )
        self.assertEqual(sym_file_code, 1)
        self.assertIn("symlink", sym_file_err.lower())
        self.assertEqual(alpha_proj.read_bytes(), b"# Original\n")

    def test_prune_universal_dry_run_and_apply_keeps_project_only_and_extra_files(
        self,
    ) -> None:
        self._write_skill("alpha", b"# Alpha\n")
        self._write_skill("beta", b"# Beta\nMaster beta line\n")
        self._write_skill("gamma", b"# Gamma\n")

        mirror_code, _, mirror_err = run_cli(
            [
                "--all",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        self.assertEqual(mirror_code, 0, msg=mirror_err)

        project = self.root / "project"
        alpha_proj = self._write_project_skill(project, "alpha", b"# Alpha\n")
        beta_proj = self._write_project_skill(
            project, "beta", b"# Beta\nOld beta line\n"
        )
        beta_notes = beta_proj.parent / "notes.md"
        beta_notes.write_bytes(b"keep me\n")
        custom_proj = self._write_project_skill(
            project, "custom-app-skill", b"# Custom App\n"
        )

        dry_code, dry_out, dry_err = run_cli(
            [
                "--prune-universal",
                str(project),
                "--diff",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
            ]
        )
        self.assertEqual(dry_code, 1, msg=f"stderr={dry_err}\nstdout={dry_out}")
        self.assertIn("KEEP    | project-only", dry_out)
        self.assertIn("custom-app-skill", dry_out)
        self.assertIn("PRUNE", dry_out)
        self.assertIn("State=MATCH", dry_out)
        self.assertIn("State=DRIFT", dry_out)
        self.assertIn("ABSENT", dry_out)
        self.assertIn("GlobalMirrors=antigravity,claude,codex", dry_out)
        self.assertIn("-Old beta line", dry_out)
        self.assertIn("+Master beta line", dry_out)
        self.assertTrue(alpha_proj.exists())
        self.assertTrue(beta_proj.exists())
        self.assertTrue(custom_proj.exists())

        apply_code, apply_out, apply_err = run_cli(
            [
                "--prune-universal",
                str(project),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
                "--force",
            ]
        )
        self.assertEqual(apply_code, 0, msg=f"stderr={apply_err}\nstdout={apply_out}")
        self.assertIn("PRUNED", apply_out)
        self.assertIn("NOTE", apply_out)
        self.assertFalse(alpha_proj.exists())
        self.assertFalse(alpha_proj.parent.exists())
        self.assertFalse(beta_proj.exists())
        self.assertTrue(beta_proj.parent.is_dir())
        self.assertEqual(beta_notes.read_bytes(), b"keep me\n")
        self.assertEqual(custom_proj.read_bytes(), b"# Custom App\n")

        recheck_code, recheck_out, _ = run_cli(
            [
                "--prune-universal",
                str(project),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
            ]
        )
        self.assertEqual(recheck_code, 0)
        self.assertIn("ABSENT", recheck_out)

        project2 = self.root / "project2"
        self._write_project_skill(project2, "alpha", b"# Alpha\n")
        p2_code, _, p2_err = run_cli(
            [
                "--prune-universal",
                str(project2),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        self.assertEqual(p2_code, 0, msg=p2_err)
        self.assertFalse((project2 / ".agents" / "skills").exists())
        self.assertFalse((project2 / ".agents").exists())

    def test_prune_universal_refuses_when_no_global_mirror_exists(self) -> None:
        self._write_skill("verify-work", b"# Verify\n")
        project = self.root / "project"
        proj_skill = self._write_project_skill(project, "verify-work", b"# Verify\n")

        code, _, err = run_cli(
            [
                "--prune-universal",
                str(project),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        self.assertEqual(code, 1)
        self.assertIn("missing global mirror(s)", err.lower())
        self.assertTrue(proj_skill.is_file())
        self.assertEqual(proj_skill.read_bytes(), b"# Verify\n")

    def test_prune_universal_refuses_partial_global_mirrors(self) -> None:
        self._write_skill("verify-work", b"# Verify\n")
        project = self.root / "project"
        proj_skill = self._write_project_skill(project, "verify-work", b"# Verify\n")

        run_cli(
            [
                "--all",
                "--targets",
                "antigravity,claude",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )

        code, _, err = run_cli(
            [
                "--prune-universal",
                str(project),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        self.assertEqual(code, 1)
        self.assertIn("missing global mirror(s) (codex)", err.lower())
        self.assertTrue(proj_skill.is_file())

    def test_prune_universal_refuses_drift_without_force_and_allows_with_force(
        self,
    ) -> None:
        self._write_skill("alpha", b"# Alpha master\n")
        self._write_skill("beta", b"# Beta master\n")
        run_cli(
            [
                "--all",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        project = self.root / "project"
        alpha_proj = self._write_project_skill(project, "alpha", b"# Alpha local edit\n")
        beta_proj = self._write_project_skill(project, "beta", b"# Beta master\n")

        self.assertEqual(
            run_cli(
                [
                    "--all",
                    "--force",
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                    "--apply",
                ]
            )[0],
            2,
        )
        self.assertEqual(
            run_cli(
                [
                    "--prune-universal",
                    str(project),
                    "--force",
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                ]
            )[0],
            2,
        )

        refuse_code, _, refuse_err = run_cli(
            [
                "--prune-universal",
                str(project),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        self.assertEqual(refuse_code, 1)
        self.assertIn("drifted", refuse_err.lower())
        self.assertIn("--force", refuse_err)
        self.assertTrue(alpha_proj.is_file())
        self.assertTrue(beta_proj.is_file())

        force_code, force_out, force_err = run_cli(
            [
                "--prune-universal",
                str(project),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
                "--force",
            ]
        )
        self.assertEqual(force_code, 0, msg=f"stderr={force_err}\nstdout={force_out}")
        self.assertIn("PRUNED", force_out)
        self.assertFalse(alpha_proj.exists())
        self.assertFalse(beta_proj.exists())

    def test_projects_dir_reports_match_drift_missing_pruned_and_rejects_apply(
        self,
    ) -> None:
        self._write_skill("alpha", b"# Alpha\nMaster\n")
        self._write_skill("beta", b"# Beta\n")

        projects = self.root / "projects"
        projects.mkdir()
        # Non-repo folder should be ignored.
        (projects / "plain-notes").mkdir()

        # OK repo (all universal skills match)
        repo_ok = projects / "app-ok"
        self._write_project_skill(repo_ok, "alpha", b"# Alpha\nMaster\n")
        self._write_project_skill(repo_ok, "beta", b"# Beta\n")

        # PRUNED repo (no universal skills, keeps project-only skill)
        repo_pruned = projects / "app-pruned"
        (repo_pruned / ".git").mkdir(parents=True)
        self._write_project_skill(repo_pruned, "custom-only", b"# Custom\n")

        # DRIFT + MISSING repo
        repo_drifted = projects / "app-drifted"
        self._write_project_skill(repo_drifted, "alpha", b"# Alpha\nOld local\n")

        scan_code, scan_out, scan_err = run_cli(
            [
                "--projects-dir",
                str(projects),
                "--diff",
                "--repo",
                str(self.repo),
            ]
        )
        self.assertEqual(scan_code, 1, msg=f"stderr={scan_err}\nstdout={scan_out}")
        self.assertIn("REPO", scan_out)
        self.assertIn("app-ok", scan_out)
        self.assertIn("OK", scan_out)
        self.assertIn("app-pruned", scan_out)
        self.assertIn("PRUNED", scan_out)
        self.assertIn("app-drifted", scan_out)
        self.assertIn("DRIFT", scan_out)
        self.assertIn("-Old local", scan_out)
        self.assertIn("+Master", scan_out)
        self.assertNotIn("plain-notes", scan_out)
        self.assertIn("Scanned 3 repo(s):", scan_out)

        # Clean pass when only OK and PRUNED repos exist.
        (repo_drifted / ".agents" / "skills" / "alpha" / "SKILL.md").write_bytes(
            b"# Alpha\nMaster\n"
        )
        miss_code, miss_out, _ = run_cli(
            ["--projects-dir", str(projects), "--repo", str(self.repo)]
        )
        self.assertEqual(miss_code, 1)
        self.assertIn("MISSING", miss_out)

        self._write_project_skill(repo_drifted, "beta", b"# Beta\n")
        ok_code, ok_out, _ = run_cli(
            ["--projects-dir", str(projects), "--repo", str(self.repo)]
        )
        self.assertEqual(ok_code, 0, msg=ok_out)

        # Subset scan must still flag MISSING when another universal skill exists locally.
        (repo_drifted / ".agents" / "skills" / "alpha" / "SKILL.md").unlink()
        subset_code, subset_out, _ = run_cli(
            ["alpha", "--projects-dir", str(projects), "--repo", str(self.repo)]
        )
        self.assertEqual(subset_code, 1, msg=subset_out)
        self.assertIn("MISSING", subset_out)

        # Non-universal skill name rejected with exit 2.
        unknown_code, _, unknown_err = run_cli(
            ["custom-only", "--projects-dir", str(projects), "--repo", str(self.repo)]
        )
        self.assertEqual(unknown_code, 2)
        self.assertIn("custom-only", unknown_err)

        # Regular file at .agents/skills must report ERROR rather than PRUNED.
        repo_bad_skills = projects / "app-bad-skills"
        (repo_bad_skills / ".agents").mkdir(parents=True)
        (repo_bad_skills / ".agents" / "skills").write_bytes(b"not a directory\n")
        bad_code, bad_out, bad_err = run_cli(
            ["--projects-dir", str(projects), "--repo", str(self.repo)]
        )
        self.assertEqual(bad_code, 1)
        self.assertIn("ERROR", bad_out)
        self.assertIn("not a directory", bad_err)

        # --projects-dir must refuse write flags.
        self.assertEqual(
            run_cli(
                [
                    "--projects-dir",
                    str(projects),
                    "--apply",
                    "--repo",
                    str(self.repo),
                ]
            )[0],
            2,
        )

    def test_prune_universal_rejects_self_conflicts_unknown_and_symlinks(self) -> None:
        self._write_skill("alpha", b"# Alpha\n")
        run_cli(
            [
                "--all",
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        project = self.root / "project"
        alpha_proj = self._write_project_skill(project, "alpha", b"# Alpha\n")
        custom_proj = self._write_project_skill(
            project, "custom-app-skill", b"# Custom\n"
        )
        prefs_file = self.root / "global-preferences.md"
        prefs_file.write_bytes(b"# Prefs\n")
        missing_dir = self.root / "does-not-exist"

        self.assertEqual(
            run_cli(
                [
                    "--prune-universal",
                    str(self.repo),
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                ]
            )[0],
            2,
        )
        self.assertEqual(
            run_cli(
                [
                    "--prune-universal",
                    str(project),
                    "--project",
                    str(project),
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                ]
            )[0],
            2,
        )
        self.assertEqual(
            run_cli(
                [
                    "--prune-universal",
                    str(project),
                    "--prefs",
                    str(prefs_file),
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                ]
            )[0],
            2,
        )
        self.assertEqual(
            run_cli(
                [
                    "--prune-universal",
                    str(project),
                    "--targets",
                    "claude",
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                ]
            )[0],
            2,
        )
        self.assertEqual(
            run_cli(
                [
                    "--prune-universal",
                    str(missing_dir),
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                ]
            )[0],
            2,
        )

        unknown_code, _, unknown_err = run_cli(
            [
                "custom-app-skill",
                "--prune-universal",
                str(project),
                "--repo",
                str(self.repo),
                "--home",
                str(self.home),
                "--apply",
            ]
        )
        self.assertEqual(unknown_code, 2)
        self.assertIn("custom-app-skill", unknown_err)
        self.assertTrue(custom_proj.is_file())

        real_is_symlink = Path.is_symlink

        def fake_dir_symlink(path_obj: Path) -> bool:
            if path_obj == project:
                return True
            return real_is_symlink(path_obj)

        with mock.patch.object(
            Path, "is_symlink", autospec=True, side_effect=fake_dir_symlink
        ):
            sym_dir_code, _, sym_dir_err = run_cli(
                [
                    "--prune-universal",
                    str(project),
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                    "--apply",
                ]
            )
        self.assertEqual(sym_dir_code, 2)
        self.assertIn("symlink", sym_dir_err.lower())
        self.assertTrue(alpha_proj.is_file())

        def fake_file_symlink(path_obj: Path) -> bool:
            if path_obj == alpha_proj:
                return True
            return real_is_symlink(path_obj)

        with mock.patch.object(
            Path, "is_symlink", autospec=True, side_effect=fake_file_symlink
        ):
            sym_file_code, _, sym_file_err = run_cli(
                [
                    "--prune-universal",
                    str(project),
                    "--repo",
                    str(self.repo),
                    "--home",
                    str(self.home),
                    "--apply",
                ]
            )
        self.assertEqual(sym_file_code, 1)
        self.assertIn("symlink", sym_file_err.lower())
        self.assertTrue(alpha_proj.is_file())


if __name__ == "__main__":
    unittest.main()
