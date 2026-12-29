# Cross-Harness & Multi-Account Guide

This workspace uses open standards so you can switch AI tools or models at any time without rewriting your workflow.

## 1. Switching AI Harnesses (Zero Rewrite)

| Harness | What It Reads Automatically | Global Preferences Path | Global Skills Path |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | `AGENTS.md` (and `GEMINI.md`), `.agents/skills/*/SKILL.md` | `~/.gemini/GEMINI.md` | `~/.gemini/config/skills/<name>/SKILL.md` |
| **Claude Code** | `CLAUDE.md` (1-line `@AGENTS.md` pointer -> reads `AGENTS.md` & `.agents/skills/` seamlessly on old & new versions; native project dir is `.claude/skills/`) | `~/.claude/CLAUDE.md` | `~/.claude/skills/<name>/SKILL.md` |
| **OpenAI Codex / ChatGPT Desktop** | `AGENTS.md`, `.agents/skills/*/SKILL.md` | `~/.codex/AGENTS.md` | `~/.agents/skills/<name>/SKILL.md` |
| **Cursor** | `AGENTS.md`, `.agents/skills/*/SKILL.md` | Cursor User Rules | `~/.agents/skills/<name>/SKILL.md` |
| **GitHub Copilot** | `AGENTS.md`, `.agents/skills/*/SKILL.md` | VS Code User Instructions | Workspace `.agents/skills/` |
| **Local Harnesses (`Pi` open-source coding CLI / LM Studio / Ollama)** | Open folder and point at `AGENTS.md` + `.agents/skills/` | Local harness config | Local harness skills folder |

### Optional: Keeping Universal Skills & Global Preferences Synced Across Harnesses
- **Project-Only Skills** (e.g., an app's custom database seed or parser) belong **strictly inside that repo's `.agents/skills/`** — never copy them globally.
- **Universal Skills** (useful even outside this repo — such as research, planning, verification, or security audits) keep their **Git master copy** in your template repo (`.agents/skills/`) and can optionally be mirrored as **plain `LF` file copies** (never Windows symlinks!) into `~/.gemini/config/skills/`, `~/.claude/skills/`, and `~/.agents/skills/` so every installed harness sees them automatically in any chat.
- **Global Preferences:** Keep one canonical personal preferences file (e.g., in a private context repo) and mirror plain `LF` copies to `~/.gemini/GEMINI.md`, `~/.claude/CLAUDE.md`, and `~/.codex/AGENTS.md` whenever updated. Workspace files always override global copies cleanly when both exist.
- **Optional Sync Helper Script:** To mirror universal skills or global preferences and verify `LF`, non-symlink, and `SHA-256` parity in one command (dry-run by default), see [optional-modules/cross-harness-sync/README.md](../../optional-modules/cross-harness-sync/README.md).
- **Spawned-Repo Override Tradeoff:** Creating a repo via GitHub's *Use this template* snapshots `.agents/skills/` locally, and local copies always override global mirrors. Keep those local copies if you do not use global mirrors or in public/standalone repos (refreshing them with `sync_mirrors.py --all --project <path>` when needed); once global mirrors are installed, you can safely remove universal template skill copies from solo/private repos with `sync_mirrors.py --prune-universal <path>` (leaving project-only skills untouched) so they inherit your global mirrors automatically forever.

> **Why a 1-line `CLAUDE.md` (`@AGENTS.md`)?** Modern Claude Code (v2.1.277+) falls back to `AGENTS.md` only when no `CLAUDE.md` exists, while older Claude setups look only for `CLAUDE.md`. A 1-line `@AGENTS.md` pointer works on **both** without duplicating a single rule or using Windows-breaking symlinks.

> **Important Note on Model-Specific Prompting:** Empirical research (*Hugging Face Meta-Harness, `arXiv:2603.28052`*) showed that structural harness rules, folder contracts, and deterministic checks transfer across models cleanly, whereas hyper-specific prompt hacks tuned to one model often fail on another. Keep `AGENTS.md` and skills focused on clear outcomes, file paths, and objective checks.

## 2. Keeping Personal vs. Business Git Identities Separated (`includeIf`)

If you use one computer for both personal repos and separate business or work repos, Git can automatically switch your commit email by folder — zero manual switching and zero accidental identity leaks:

1. Set your default personal identity in `~/.gitconfig`:
   ```ini
   [user]
       name = Your Name
       email = your-github-noreply@users.noreply.github.com
   [includeIf "gitdir:~/Projects/business/"]
       path = ~/.gitconfig-business
   ```
   *(On Windows, use forward slashes like `gitdir:C:/Users/<you>/Projects/business/`.)*
2. Put your separate business identity inside `~/.gitconfig-business`:
   ```ini
   [user]
       name = Your Name
       email = you@your-business-domain.com
   ```
3. Verify anytime inside a business repo by running `git config user.email`.

## 3. Keeping OneDrive / Cloud Drives Safe From `.git` Corruption

**Never place a live Git repository (`.git/` folder) directly inside a OneDrive, Google Drive, or Dropbox synced folder.** Continuous cloud file locking frequently corrupts `.git/objects/` and creates `index.lock` conflicts across computers.

Instead:
- Keep live `.git` repos in a normal local folder (e.g., `~/Projects/` or `C:\Users\<you>\Projects\`) and **back them up via GitHub** (public or private repos).
- Keep non-Git private real datasets (`data/private/` exports, raw financial CSVs, sensitive docs) safely inside your cloud drive (e.g., `OneDrive/Private-App-Data/`).

## 4. Optional: Separate Private Context Hub (The 2-Repo Pattern)

This template stays focused on **one project per repository** so spawned software repos stay lean and safe to share publicly. If you also want a durable home for personal AI preferences, career summaries, and rough project ideas, keep a **separate Private GitHub repository** alongside your app repos:

- **Starter folder map, `.gitignore`, harvest playbook, and opt-in sync skill:** See [optional-modules/context-hub/README.md](../../optional-modules/context-hub/README.md) (Single Source of Truth).
- **Clean Idea-to-Build Handoff:** Brainstorm and refine a brief in your private hub -> click **Use this template** on `portable-ai-workspace` -> clone into a fresh `Projects/<project-name>` folder -> open that new folder in a fresh AI chat and paste your brief as message #1. Never store application source code or high-sensitivity PII/financial/medical/legal records inside your private context hub.
