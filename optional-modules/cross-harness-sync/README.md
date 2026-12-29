# Optional Module: Cross-Harness Mirror Sync (`cross-harness-sync/`)

> **Dormant by Default:** You do **not** need this module to use **Portable AI Workspace**. Use it only if you mirror universal skills (`.agents/skills/*/SKILL.md`) or a canonical global preferences file across multiple local AI harnesses (**Google Antigravity**, **Claude Code**, and **OpenAI Codex / Cursor**).

## What It Does

`sync_mirrors.py` is a zero-dependency Python 3 standard-library script (`argparse`, `difflib`, `hashlib`, `pathlib`) that replaces manual 4-file edits and copy-paste PowerShell hash checks with one deterministic command:

- **Dry-run by default:** Reports `OK`, `MISSING`, or `DRIFT` with byte size, `HasCR`, `Symlink`, and `SHA-256` without modifying any file. Add `--diff` to print a unified `mirror -> master` diff on `DRIFT` so you can verify no mirror is ahead before applying.
- **Explicit writes (`--apply`):** Copies exact `LF` bytes into each target folder and re-reads every written file to verify byte-for-byte `SHA-256` parity.
- **Built-in safety checks:**
  - Rejects `CRLF` (`\r`) in master source files so line-ending drift is never silently copied.
  - Refuses to overwrite symlink targets or traverse symlinked target directories (zero Windows symlinks).
  - Blocks path-traversal skill names (e.g., `../`, `/`, `\`).
  - Supports spawned-repo management via `--project <path>` (refreshes universal skills in public/standalone repos without touching project-only skills; rejects `--prefs` so private preferences never enter an app repo), `--prune-universal <path>` (verifies **all 3** global harness mirrors exist before deleting any local copy, refuses to delete `State=DRIFT` copies on `--apply` unless `--force` is passed, and preserves project-only skills and non-empty directories), and `--projects-dir <path>` (read-only batch parity table across sibling repositories).

### Target Mirror Paths

| Target (`--targets`) | Universal Skill Mirror (`<name>`) | Global Preferences Mirror (`--prefs <path>`) |
| :--- | :--- | :--- |
| `antigravity` | `~/.gemini/config/skills/<name>/SKILL.md` | `~/.gemini/GEMINI.md` |
| `claude` | `~/.claude/skills/<name>/SKILL.md` | `~/.claude/CLAUDE.md` |
| `codex` | `~/.agents/skills/<name>/SKILL.md` | `~/.codex/AGENTS.md` |

---

## Quick Start

Requires Python 3.10+ (`uv run --no-project python` on Windows/macOS/Linux, or `python3` if installed). Zero `pip` packages needed.

*(Windows tip: if `uv run` hits `os error 448` on a Python junction, invoke the versioned `cpython-3.12.x-...\python.exe` directly or run `uv python install --reinstall`.)*

### 1. Dry-Run / Verify Parity (Default — Zero Writes)
```text
# Windows (with uv) / Cross-OS:
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py verify-work
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py verify-work --diff
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --all
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --prefs ../<your-context-hub>/global-preferences.md

# macOS / Linux (standard python3):
python3 optional-modules/cross-harness-sync/sync_mirrors.py --all
```
Exit code `0` means every checked mirror matches the master file (`HasCR=False`, `Symlink=False`, matching `SHA-256`). Exit code `1` means at least one target is `MISSING`, `DRIFT`, or errored.

### 2. Apply Plain `LF` Mirrors (`--apply`)
```text
# Sync one updated skill across all 3 harnesses:
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py verify-work --apply

# Sync all universal skills to a subset of harnesses:
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --all --targets antigravity,claude --apply

# Sync a canonical global preferences file:
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --prefs ../<your-context-hub>/global-preferences.md --apply
```

### 3. Spawned-Repo Sync & Prune
```text
# Public/standalone repo keeping local .agents/skills/ (dry-run, then apply):
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --all --project ../<public-repo> --diff
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --all --project ../<public-repo> --apply

# Solo/private repo inheriting global mirrors (verifies all 3 global mirrors exist first; refuses DRIFT unless --force):
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --prune-universal ../<private-repo> --diff
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --prune-universal ../<private-repo> --apply
# Only after inspecting --diff if you intentionally want to discard local edits:
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --prune-universal ../<private-repo> --apply --force

# Read-only batch parity scan across sibling repos:
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --projects-dir ..
uv run --no-project python optional-modules/cross-harness-sync/sync_mirrors.py --projects-dir .. --diff
```

### 4. Pulling Upstream Template Updates
1. **Update your base template clone:** Run `git pull` on a direct clone (or click **Sync fork -> Update branch** on GitHub and run `git pull` on a fork).
2. **Propagate updates locally:** Run `sync_mirrors.py --all --apply` to refresh global mirrors (any pruned solo/private repo inherits them automatically), and run `sync_mirrors.py --all --project ../<repo> --apply` for any repo keeping local `.agents/skills/`.
3. **Older vs. newer spawned repos:** If you spawn `<project-1>`, upstream updates are published, and later you spawn `<project-2>`, `<project-2>` automatically gets the latest upstream files while `<project-1>` stays on its original snapshot (GitHub's *Use this template* creates an independent Git history). Even if `<project-1>`'s older skills were previously mirrored globally, `<project-2>`'s newer local `.agents/skills/` overrides older global mirrors immediately — while `<project-1>` keeps its older local copies until you refresh your base clone + global mirrors (or run `sync_mirrors.py --all --project ../<project-1>`).

### 5. Run the Self-Contained Unit Tests
All tests run in isolated temporary directories (`--repo` and `--home` overrides) and never touch your real home folder:
```text
uv run --no-project python -m unittest discover -s optional-modules/cross-harness-sync -v
```

---

## Plug In & Clean Unplug

- **Plug In:** Run `sync_mirrors.py` directly from this folder whenever you update a universal skill or global preferences file.
- **Clean Unplug:** Delete `optional-modules/cross-harness-sync/` (or ignore it in spawned software repos). Zero impact on the core workspace.
