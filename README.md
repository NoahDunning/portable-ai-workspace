# Portable AI Workspace

**This folder makes it easier to build projects with AI — apps, websites, research, or plans — without the AI losing track, guessing wrong, or locking you into one AI tool.**

> **License & Evaluation Note:** Free for personal and noncommercial use under the [PolyForm Noncommercial License 1.0.0](./LICENSE). Recruiters, hiring managers, and interviewers are explicitly permitted to view, clone, and run this repository (and any project built from it) locally to evaluate **Noah Dunning** as a candidate.

---

## How It Helps You Build

Most AI chats start strong and slowly get messy: the AI forgets your rules, guesses requirements instead of asking, breaks old files, or mixes private data with things you want to share. This folder fixes that automatically with plain-text instructions and [11 built-in playbooks](./docs/reference/architecture.md#11-core-auto-triggering-skills-agentsskills). Here are 5 highlights of what they do:

1. **Researches and fact-checks before guessing:** Checks multiple independent sources, flags questionable claims for you to review, and generates a fair `ATTRIBUTION.md` when you want to publish your work.
2. **Interviews you and refines the plan until you're happy:** Asks clear questions one at a time (with recommended defaults) and repeats the plan review until you are satisfied — before writing code or changing files.
3. **Builds cleanly and proves it works:** Writes small, focused pieces with tests first, runs a fresh second-pass review to strip out bloat, and proves everything runs before saying "done."
4. **Keeps private data out of public folders:** Separates fake demo data (`data/sample/`) from real personal files (`data/private/`, automatically hidden from GitHub) and checks for leaked secrets or unsafe third-party skills.
5. **Checks that the whole project stays aligned:** Can audit your entire folder read-only to catch stale docs, broken links, or scope drift before they slow you down.

---

## Works With Any AI Tool — Switch Anytime

Everything in this folder is **plain text (Markdown) and Git** with zero required software installs (no Python, Node.js, or special paid apps needed to open it).

- **Use it on Windows, macOS, or Linux** without broken shortcuts or line-ending bugs.
- **Switch AI tools or models whenever you want** — Google Antigravity, Claude Code, OpenAI Codex / ChatGPT Desktop, Cursor, GitHub Copilot, or local models — without starting your setup over.

---

## 3-Minute Quick Start

### For Everyday Users (Zero Git Needed)
1. Click the green **Code** button above -> **Download ZIP**, and unzip it into a normal folder on your computer.
2. Double-click **`guide.html`** to open the offline visual guide in your web browser (works completely offline), or read **[START-HERE.md](./START-HERE.md)**.
3. Open this folder in an AI app that can read local folders (such as **Google Antigravity**, Claude Desktop Code tab, or ChatGPT Desktop) and type:
   > **`Help me set this up.`**

The AI will walk you through setup one plain-English question at a time (including safely cleaning up an existing messy folder without deleting anything).

### For Developers & New Projects (GitHub Template)
1. Click **Use this template** on GitHub -> clone the new repo into a local folder outside OneDrive/Dropbox (e.g., `~/Projects/` or `C:\Users\<you>\Projects\`).
2. Open the folder in your AI coding tool and describe what you want to build in plain English — the rules and playbooks trigger automatically.

> **Publishing a project built from this workspace?**
> - **Noncommercial use only:** Keep [LICENSE](./LICENSE) and [ATTRIBUTION.md](./ATTRIBUTION.md) intact (never delete or replace `LICENSE`). Commercial use is not permitted under PolyForm Noncommercial 1.0.0.
> - **Make the README yours:** When publishing your own noncommercial project on GitHub, replace `README.md` with your project's description and keep a short link to `./LICENSE` and `./ATTRIBUTION.md` so visitors don't mistake your project for this template.
> - **Clean up template front-door files:** Once a spawned repo is initialized, you can safely delete `START-HERE.md` and `guide.html` (just make sure your new `README.md` doesn't link to them).
> - **Manage spawned-repo skills & scaffolding:** Remove any unused `optional-modules/` folders, and optionally use `optional-modules/cross-harness-sync/sync_mirrors.py` to refresh local skills (`--project`), remove duplicate universal skills in solo/private repos once all global mirrors are installed (`--prune-universal`), or audit parity across sibling repos (`--projects-dir`).

---

## What Belongs Here vs. What Doesn't (Scope)

- **In Scope:** Building any structured project with AI — apps, websites, scripts, research reports, or plans. It works for code and non-code projects alike, and is built to handle **software projects best**.
- **Out of Scope:** This template is the **workbench** for building things, not a pre-stuffed personal life tracker, daily habit coach, or private diary. *(Want to build a habit tracker, budget tool, or meal planner? Use this workbench to build it cleanly in its own separate repo!)*

---

## Go Deeper ("Under the Hood")

- **Full Technical Explainer:** Architecture diagram, empirical research citations (`arXiv`), cross-tool compatibility table, and complete breakdown of all 11 skills -> **[docs/reference/architecture.md](./docs/reference/architecture.md)**
- **Switching AI Tools & Multi-Account Git Setup:** **[docs/reference/cross-harness-guide.md](./docs/reference/cross-harness-guide.md)**
- **Optional Add-Ons (UI, Diagrams, Research Tools, Cloud GPU, AI Evals, Private Context Hub, Cross-Harness Sync, Repo Hygiene):** **[optional-modules/README.md](./optional-modules/README.md)**
- **Credits & License:** **[ATTRIBUTION.md](./ATTRIBUTION.md)** and **[LICENSE](./LICENSE)**
