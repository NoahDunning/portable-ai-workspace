---
name: onboard-workspace
description: >-
  Use automatically when a new user opens this workspace for the
  first time, asks "help me set this up", "I'm new here", "how do I use this?",
  or brings an existing messy AI setup/folder they want cleaned up without
  doing a scary clean install.
---

# Onboard Workspace (Friendly Guided Setup & Existing-Harness Cleanup)

Guide both technical learners and non-technical users through a warm, zero-jargon setup one question at a time.

## Step 1 — Coding Agent Harness vs. Web Chat Check (ALWAYS FIRST!)

Ask or detect how the user is currently accessing this workspace:
- **Local Coding Agent Harness** (Google Antigravity Desktop/CLI, Claude Code / Claude Desktop Code tab, OpenAI Codex / ChatGPT Desktop with folder access, Cursor, VS Code Copilot, or local `Pi` — open-source coding CLI) -> **Ideal!** Confirm full automatic support (`AGENTS.md` + auto-triggered skills + local file/test tools).
  - *Tip for non-technical Antigravity users:* Mention they can flip **`Settings > General > Knowledge Work`** for a clean, simplified interface without intimidating code diffs.
- **Regular Browser Web Chat Assistant** (ChatGPT web, Claude web, Gemini web):
  - **Recommend switching to a local coding agent harness if they can** (give a simple 2-line pointer, e.g., Google Antigravity desktop app or Claude/ChatGPT desktop with folder access).
  - **If they CANNOT switch** (e.g., locked work laptop, Chromebook, phone-only, or free web chat), explain clearly and honestly:
    - **Upsides:** Zero software installs, works in any browser or phone, and all Markdown templates (`START-HERE.md`, `docs/`, `guide.html`) remain completely human-readable and copy-pasteable.
    - **Downsides:** Web chat cannot read your local folders automatically, will **not** auto-load `AGENTS.md` or auto-trigger `.agents/skills/`, and cannot run local tests or edit files directly — you will need to paste `AGENTS.md` (or specific skill files) into your chat manually.

## Step 2 — Clean Start vs. Existing Messy Setup

Ask: *"Are you starting fresh, or do you already have an existing folder/AI setup (old `CLAUDE.md`, `GEMINI.md`, prompts, or messy files) that you want cleaned up without losing anything?"*
- If **Existing Messy Setup:** Invoke `.agents/skills/workspace-architect/SKILL.md` **Mode 2 (Safe Migration & Cleanup)**: Read-Only Audit -> Dry-Run Proposal Table -> Explicit Approval -> Non-Destructive `legacy/` Quarantine -> Deduplicate into Single Source of Truth! Never force a scary clean install.

## Step 3 — Preferred Depth Mode (Simple vs. Full Picture)

Ask: *"How do you want me to talk to you in this workspace?"*
- **Simple Mode (Non-Tech Friendly):** Plain everyday language, hide technical jargon unless asked, focus on outcomes and guided choices.
- **Full-Picture Mode (Novice Learner / Developer):** Show all real file paths, Git commands, schemas, and tradeoffs — while still explaining every technical term in plain English!

Apply the user's choice immediately in this session, and optionally record it in their global preferences file or gitignored `personal/` notes (so personal preference never pollutes shared Git repos).

## Step 4 — OS, Optional Global Skill Mirroring & Quick Orientation

1. Ask whether they are on **Windows, macOS, or Linux**, confirm zero extra tools are needed to start, and point them to `guide.html` (offline visual launcher with Simple <-> Full X-Ray switch).
2. **Optional Global Availability (Local Harnesses Only):** Ask if they also want the core universal skills mirrored as plain `LF` file copies (zero symlinks) into their local global harness skill folders (see `docs/reference/cross-harness-guide.md`) so the skills work even in chats outside this repository. Only mirror after explicit approval.
3. **Universal Skill Inheritance Choice (Spawned Repos Only):**
   - **If you did NOT mirror universal skills globally in item 2:** Keep local `.agents/skills/` intact (it is your only copy). To pull future template updates later, run `sync_mirrors.py --all --project <repo>` from an updated `portable-ai-workspace` clone.
   - **If you DID mirror universal skills globally and this is a solo/private repo:** Offer to remove the duplicate universal skill copies locally (`optional-modules/cross-harness-sync/sync_mirrors.py --prune-universal <repo>`, which verifies global mirrors exist before deleting anything) so the repo inherits future global mirror updates automatically.
     - *Tip:* After pruning, replace local `.agents/skills/<name>/SKILL.md` paths in `AGENTS.md` with plain skill names so agents load global mirrors without hitting missing local paths.
   - **If this is a public/standalone repo (with or without global mirrors):** Keep local `.agents/skills/` copies so external cloners get a complete standalone workspace, and refresh them anytime via `sync_mirrors.py --all --project <repo>`.
4. **Template Scaffolding Cleanup (Spawned Repos Only):** After setup in a newly spawned repo, show a read-only dry-run list and ask for explicit approval (never delete automatically) to:
   - Delete template-only front-door files (`START-HERE.md`, `guide.html`) once initialized — or rewrite `START-HERE.md` for the project's own users — and make sure `README.md` and `AGENTS.md` have no leftover links to deleted files.
   - Replace the template `README.md` (keeping links to `./LICENSE` and `./ATTRIBUTION.md` for public/noncommercial projects), customize `AGENTS.md`'s 1-sentence **Purpose** and **Commands** block, and later overwrite `docs/reference/architecture.md` with the actual project's architecture.
   - Check for duplicate universal `.agents/skills/` copies: if all global mirrors exist and this is a solo/private repo, offer `sync_mirrors.py --prune-universal <repo> --diff` (then `--apply`) and update `AGENTS.md` routing entries to plain skill names.
   - Remove any unused `optional-modules/` folders you do not need.
5. Confirm they can simply state what they want to do in plain English in any new chat from here on out.

## Step 5 — Optional Modules (Only If Needed)

Keep `optional-modules/` dormant unless they mention building a web UI (`frontend-ui/`), interactive diagrams (`visual-arch/`), high-stakes web/video research (`research-tools/`), cloud GPU workloads (`colab-gpu/`), apps calling an AI/LLM at runtime (`ai-evals/`), or a separate private personal/career Context Hub repo (`context-hub/`).
