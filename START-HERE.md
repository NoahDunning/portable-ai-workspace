# START HERE — Welcome to Your Portable AI Workspace

**This folder makes it easier to build projects with AI — apps, websites, research, or plans — and lets you switch between AI tools and models anytime without starting over.**

> **Want a visual, clickable guide with a Simple Mode <-> Full X-Ray Mode toggle?**
> Double-click **`guide.html`** in this folder to open it in any web browser (works completely offline on Windows, macOS, and Linux — zero installs!).

Choose the track that fits you right now — both tracks use the **exact same folder** underneath, and you can switch anytime:

---

## Track A: Simple Mode (Everyday Users & Quick Start)

You don't need to know Git, code, or hidden config files to use this workspace.

### 1. Get the Folder on Your Computer
- On GitHub, click the green **Code** button -> **Download ZIP**, and unzip it into a normal folder on your computer (Windows, Mac, or Linux).
- *(Tip: if you use Git later, keep Git code folders outside OneDrive/Dropbox and let GitHub be your cloud backup!)*

### 2. Open It in an AI App That Can Read Local Folders (Recommended)
Open this folder inside an AI app with local folder access (you can switch between them anytime — your files stay plain text):
- **Google Antigravity** (Desktop App): Open this folder as your workspace. Want a cleaner, less technical screen? Go to **`Settings > General`** and switch Layout to **`Knowledge Work`**.
- **Claude Desktop (Code tab) / ChatGPT Desktop / Cursor:** Open or point the app at this folder.

*(Stuck in a regular web browser chat like chatgpt.com or gemini.google.com? You can still use this! Just paste `AGENTS.md` into your chat, though web chat won't edit files or auto-trigger skills automatically.)*

### 3. Say One Sentence to Get Started
Open a brand-new chat inside this folder and type:
> **`Help me set this up.`**

The AI will walk you through a short plain-English Q&A (asking whether you're starting fresh or want it to **safely clean up an existing messy folder without deleting anything**, and whether you want **Simple plain-English explanations** or the **Full Technical Picture**).

After that, just tell the AI what you want to build in normal English — no commands to memorize:
- *"Research [this topic/playlist] and fact-check the claims."* -> Cross-verified report, Audit Queue, and fair `ATTRIBUTION.md`.
- *"I want to build [idea]. Help me plan it."* -> Iterative interview & plan loop until you are 100% happy with the plan.
- *"What's going on here again?"* -> Instant 4-part status catch-up (**Level Set**).
- *"Check if everything in this project is aligned."* -> Read-only audit for stale docs, broken links, or scope drift.
- *"Wait what? Explain that in plain English."* -> Instant zero-jargon translation.
- *"Check my work before I share it."* -> Automatic quality & privacy check.

---

## Track B: Full Technical Picture (Developers & Curious Learners)

Nothing is hidden from you. Here is every real moving part inside this repository:

| Path | What It Actually Does |
| :--- | :--- |
| `AGENTS.md` | Canonical thin router (<=120 lines) auto-injected at session start by Antigravity, Codex, Cursor, Copilot, and local harnesses. |
| `CLAUDE.md` | 1-line `@AGENTS.md` pointer giving old and new Claude Code versions identical instructions with zero duplication and zero Windows symlinks. |
| `.agents/skills/*/SKILL.md` | 11 zero-dependency, auto-triggering open-standard skills (`model-and-escalation-router`, `evidence-based-research`, `project-research-lookup`, `interview-and-plan`, `project-alignment-audit`, `workspace-architect`, `tdd-and-minimal-code`, `deslop-and-review`, `verify-work`, `security-audit`, `onboard-workspace`). |
| `docs/active/` | Living in-flight plans (prompted to archive automatically when finished). |
| `docs/decisions/` | Short Architecture Decision Records (`0001-topic.md` via `0000-adr-template.md`) explaining *what + why*. |
| `docs/reference/` | Evergreen architecture explainer (`architecture.md`), `GLOSSARY.md`, and cross-harness switching guide. |
| `docs/archive/` | Historical finished work explicitly stamped `ARCHIVED — DO NOT FOLLOW`. |
| `data/sample/` vs. `data/private/` | Public fake demo datasets (`data/sample/`) vs. strictly gitignored real personal numbers (`data/private/`). |
| `personal/` & `legacy/` | Strictly gitignored local scratchpad (`personal/`) and non-destructive Safe Migration quarantine (`legacy/`). |
| `.gitattributes`, `.gitignore`, `.env.example`, `.vscode/settings.json` | Cross-OS `LF` line-ending hygiene, secret blocking, and clean VS Code defaults. |
| `optional-modules/` | Dormant plug-in guides (Frontend UI anti-slop, Visual Diagrams/Excalidraw, Research MCPs, Google Colab GPU, AI Evals, Private Context Hub, Cross-Harness Sync, Repo Hygiene) with zero core dependencies. |

### Developer Quick Start (GitHub Template)
1. Click **Use this template** on GitHub -> clone locally into a clean non-OneDrive folder (e.g., `~/Projects/` or `C:\Users\<you>\Projects\`).
2. Open in **Google Antigravity** (`Settings > General > Software Engineering`) and/or **VS Code**.
3. Update the 1-sentence **Purpose** and **Commands** block in `AGENTS.md` for your new project, add project terms to `docs/reference/GLOSSARY.md`, and describe what you want to build in a new chat.
4. Once initialized, you can delete template-only front-door files (`START-HERE.md`, `guide.html`) and replace `README.md` (keep `./LICENSE` and `./ATTRIBUTION.md` intact for noncommercial repos, and remove any stale links to deleted files).

---

> **Publishing a project built from this folder?** Noncommercial use only: keep [LICENSE](./LICENSE) and [ATTRIBUTION.md](./ATTRIBUTION.md) intact (never delete or replace `LICENSE`), and replace `README.md` with your own project description linking back to `./LICENSE`.
