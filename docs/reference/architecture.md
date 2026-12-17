# Workspace Architecture (`Feed-Forward Guides + Feedback Sensors`)

## The Core Mental Model: `Agent = Model + Harness`

An AI model by itself is a "brain in a jar" — it takes tokens in and outputs probability-weighted tokens out. It cannot read files, run tests, or verify whether its own answer is true. Your **harness** (Google Antigravity, Claude Code, Codex, Cursor, Copilot, or local `Pi`) gives that brain hands, memory, and safety checks.

This workspace configures the **harness** using two complementary pillars:

1. **Feed-Forward Guides (Curated Context Before Action):**
   - **`AGENTS.md` (Always-On Router):** Re-injected by the harness at the start of every session so core guardrails survive long chats (unlike casual rules typed in message #1, which get truncated or buried). Kept strictly <=120 lines to avoid attention dilution (*ETH Zurich `arXiv:2602.11988`*).
   - **Explicit Markdown Routing Over Naive Vector RAG:** Empirically, embedding search confuses antonyms with synonyms and separates short notes by razor-thin margins. Explicit human-readable routing tables and relative file paths let any model navigate deterministically.
   - **Progressive Disclosure (`.agents/skills/`):** Only short `name` + `description` triggers load upfront; full playbooks load only when needed, protecting the context "smart zone."
   - **Lifespan-Sorted `docs/`:** Separates `active/` (in flight), `decisions/` (permanent *why*), `reference/` (evergreen maps & `GLOSSARY.md`), and `archive/` (`ARCHIVED — DO NOT FOLLOW`).
2. **Feedback Sensors (Objective Verification After Action):**
   - **Deterministic Checks First (The Poteto Pyramid):** Clean module boundaries -> automated tests, linters, typecheckers -> runtime/browser verification -> prose rules -> human review. Whenever you correct an AI twice on something machine-checkable, convert that correction into a deterministic test or linter rule.
   - **Two-Desk Fresh Review (`deslop-and-review`):** Never let the bloated session that wrote code grade its own homework. Split review into a fresh **Spec Reviewer** (did we build what was agreed?) and **Standards Reviewer** (code smells, dead workarounds, verbosity) while keeping long "don't" lists *out* of `AGENTS.md`.
   - **Anti-Hobbling Maintenance (`workspace-architect`):** Every ~6 months (or on major model upgrades), A/B test rules and skills (*With Skill vs. Without Skill*) and prune anything smarter models handle natively.

## Shared Repo Memory vs. Personal External Memory

- **Inside This Repo (Shared Truth):** `AGENTS.md`, `GLOSSARY.md`, `docs/decisions/`, `docs/reference/`, `.agents/skills/`, and `data/sample/`. Every branch, teammate, friend, or recruiter sees the exact same clean truth.
- **Outside This Repo (Personal / Cross-Branch State):** Personal bio, job-search tracking, multi-branch scratchpads, and raw private datasets belong in your separate private context hub (or gitignored `personal/` / `data/private/` backed up outside public Git). This prevents personal habits from leaking across repos and avoids branch/worktree conflicts.

## Cross-OS Portability Rules (Windows, macOS, Linux)

1. **Zero-dependency core:** Pure Markdown + Git + single-file HTML — no Node.js, Python, or Bash required to open and use the workspace.
2. **Zero symlinks:** Windows blocks symlinks without Admin/Developer Mode (`core.symlinks=false`); use plain-text `@AGENTS.md` pointers instead.
3. **Forced `LF` line endings (`.gitattributes`):** Eliminates cross-OS CRLF diffs and broken scripts.
4. **No Unix-only `.sh` hooks in shared templates:** Hook runners differ across OSes (e.g., `cmd /c` on Windows vs. `sh -c` on Unix). Keep shared automation in platform-neutral project tooling when a project needs it.
5. **Relative forward-slash paths only:** Never hardcode `C:\Users\...` or `/Users/...`.
