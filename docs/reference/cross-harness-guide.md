# Cross-Harness & Multi-Account Guide

This workspace uses open standards so you can switch AI tools or models at any time without rewriting your workflow.

## 1. Switching AI Harnesses (Zero Rewrite)

| Harness | What It Reads Automatically | Global Personal Preferences Path |
| :--- | :--- | :--- |
| **Google Antigravity** | `AGENTS.md` (and `GEMINI.md`), `.agents/skills/*/SKILL.md` | `~/.gemini/GEMINI.md` |
| **Claude Code** | `CLAUDE.md` (1-line `@AGENTS.md` pointer -> reads `AGENTS.md` seamlessly on old & new versions), `.agents/skills/` | `~/.claude/CLAUDE.md` |
| **OpenAI Codex / ChatGPT Desktop** | `AGENTS.md`, `.agents/skills/*/SKILL.md` | `~/.codex/AGENTS.md` |
| **Cursor** | `AGENTS.md`, `.agents/skills/*/SKILL.md` | Cursor User Rules |
| **GitHub Copilot** | `AGENTS.md`, `.agents/skills/*/SKILL.md` | VS Code User Instructions |
| **Local Harnesses (`Pi` / LM Studio / Ollama)** | Open folder and point at `AGENTS.md` + `.agents/skills/` | Local harness config |

> **Why a 1-line `CLAUDE.md` (`@AGENTS.md`)?** Modern Claude Code (v2.1.277+) falls back to `AGENTS.md` only when no `CLAUDE.md` exists, while older Claude setups look only for `CLAUDE.md`. A 1-line `@AGENTS.md` pointer works on **both** without duplicating a single rule or using Windows-breaking symlinks.

> **Important Note on Model-Specific Prompting:** Empirical research (*Hugging Face Meta-Harness, `arXiv:2603.28052`*) showed that structural harness rules, folder contracts, and deterministic checks transfer across models cleanly, whereas hyper-specific prompt hacks tuned to one model often fail on another. Keep `AGENTS.md` and skills focused on clear outcomes, file paths, and objective checks.

## 2. Keeping Personal vs. Business Git Identities Separated (`includeIf`)

If you use one computer for both personal/portfolio repos and separate business or work repos, Git can automatically switch your commit email by folder — zero manual switching and zero accidental identity leaks:

1. Set your default personal/career identity in `~/.gitconfig`:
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
