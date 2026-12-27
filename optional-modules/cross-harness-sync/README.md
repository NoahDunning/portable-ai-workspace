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

### Target Mirror Paths

| Target (`--targets`) | Universal Skill Mirror (`<name>`) | Global Preferences Mirror (`--prefs <path>`) |
| :--- | :--- | :--- |
| `antigravity` | `~/.gemini/config/skills/<name>/SKILL.md` | `~/.gemini/GEMINI.md` |
| `claude` | `~/.claude/skills/<name>/SKILL.md` | `~/.claude/CLAUDE.md` |
| `codex` | `~/.agents/skills/<name>/SKILL.md` | `~/.codex/AGENTS.md` |

---

## Quick Start

Requires Python 3.10+ (`uv run --no-project python` on Windows/macOS/Linux, or `python3` if installed). Zero `pip` packages needed.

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

### 3. Run the Self-Contained Unit Tests
All tests run in isolated temporary directories (`--repo` and `--home` overrides) and never touch your real home folder:
```text
uv run --no-project python -m unittest discover -s optional-modules/cross-harness-sync -v
```

---

## Plug In & Clean Unplug

- **Plug In:** Run `sync_mirrors.py` directly from this folder whenever you update a universal skill or global preferences file.
- **Clean Unplug:** Delete `optional-modules/cross-harness-sync/` (or ignore it in spawned software repos). Zero impact on the core workspace.
