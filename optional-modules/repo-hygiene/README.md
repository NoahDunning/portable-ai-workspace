# Optional Module: Repo Hygiene Checker (`repo-hygiene/`)

> **Dormant by Default:** You do **not** need this module or Python installed to use **Portable AI Workspace**. Your core workspace remains 100% zero-dependency plain Markdown + Git across Windows, macOS, and Linux.

## What It Does

`check_hygiene.py` is a zero-dependency, read-only Python 3.10+ standard-library sensor that runs 10 deterministic repository hygiene and alignment checks across tracked and untracked non-ignored files in one command (and on GitHub pull requests via `.github/workflows/repo-hygiene.yml`):

**Hard-Fail Checks (Exit `1`):**
1. **`agents-length`:** Root `AGENTS.md` stays `<= 120` lines.
2. **`claude-pointer`:** `CLAUDE.md` (when present) contains only the 1-line `@AGENTS.md` pointer.
3. **`gitignore-guardrails`:** `.gitignore` (when present) blocks `.env`, `data/private/`, and `personal/`.
4. **`no-tracked-handoffs`:** Zero tracked or untracked non-ignored files inside any `_handoffs/` directory inside the repository (cross-repo handoffs belong in the non-Git sibling `../_handoffs/<repo>/` directory).
5. **`symlinks`:** Zero filesystem symlinks **and** zero Git index mode `120000` symlinks (catches symlinks on Windows even when `core.symlinks=false`).
6. **`crlf`:** Zero `CR`/`CRLF` bytes in text files (binary files and NUL-containing files are skipped automatically).
7. **`markdown-links`:** Every relative Markdown link points to an existing file or folder, and `#fragment` anchors match real Markdown headings (fenced code blocks, inline backticks, and external URLs are skipped).
8. **`local-paths`:** Flags leaked local machine paths (`C:\Users\<name>`, `C:/Users/<name>`, `/Users/<name>`, and `file:///<path>`) while allowing documented placeholders (`<you>`, `...`).
9. **`skill-counts` (template-repo only):** Counts `.agents/skills/*/SKILL.md` and checks matching counts in `README.md`, `START-HERE.md`, `guide.html`, and `docs/reference/architecture.md` **only in repositories that still match the workspace template structure** (spawned or pruned repos keeping project-only skills skip cleanly).

**Warning Check (Exit `0`, or Exit `1` with `--strict`):**
10. **`audit-due-date` (template-repo only):** Checks `Next Review Due: YYYY-MM-DD` in `.agents/skills/workspace-architect/SKILL.md` against today's date (`--today` override supported) and warns when overdue in the template repository itself (spawned app repos skip cleanly).

Works identically on **Windows, macOS, and Linux**, uses pure ASCII output (safe on Windows `cp1252`), and falls back to a safe directory walk when run on a Download ZIP folder without `.git`.

---

## Quick Start

Requires Python 3.10+ (`uv run --no-project python` on Windows/macOS/Linux, or `python3` if installed). Zero `pip` packages needed.

*(Windows tip: if `uv run` hits `os error 448` on a Python junction, invoke the versioned `cpython-3.12.x-...\python.exe` directly or run `uv python install --reinstall`.)*

### 1. Run the Read-Only Hygiene Check
```text
# Windows (with uv) / Cross-OS:
uv run --no-project python optional-modules/repo-hygiene/check_hygiene.py
uv run --no-project python optional-modules/repo-hygiene/check_hygiene.py --strict

# macOS / Linux (standard python3):
python3 optional-modules/repo-hygiene/check_hygiene.py
```

Exit code `0` means no hard failures (and no warnings when `--strict` is set). Exit code `1` means at least one failure (or warning under `--strict`). Exit code `2` means invalid CLI arguments.

### 2. Run the Self-Contained Unit Tests
All tests run in isolated temporary directories and pass on standard Windows without Admin or Developer Mode:
```text
uv run --no-project python -m unittest discover -s optional-modules/repo-hygiene -v
```

---

## Plug In & Clean Unplug

- **Plug In:** Run `check_hygiene.py` locally anytime or rely on `.github/workflows/repo-hygiene.yml` on GitHub PRs.
- **Clean Unplug:** Delete `optional-modules/repo-hygiene/`. The GitHub Actions workflow checks whether the folder exists first and skips gracefully if removed.
