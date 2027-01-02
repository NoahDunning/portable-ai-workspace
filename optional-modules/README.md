# Optional Modular Add-Ons (`optional-modules/`)

> **Dormant by Default:** You do **not** need to install any of these modules to use **Portable AI Workspace**. Your core workspace is 100% zero-dependency plain Markdown + Git across Windows, macOS, and Linux.

Plug in an optional module **only** inside a specific project that genuinely needs it — and unplug it cleanly anytime with zero technical debt left behind in your core!

| Module | Folder | When to Plug In | Prerequisites |
| :--- | :--- | :--- | :--- |
| **Frontend UI Anti-Slop** | [frontend-ui/](./frontend-ui/README.md) | Building interactive JS/TS web apps / PWAs and avoiding generic AI gradients/layouts | Pure Markdown (core steps); Node.js 18+/22+ for optional `impeccable` & `oxlint` |
| **Visual Architecture & Diagrams** | [visual-arch/](./visual-arch/README.md) | Generating explorable architecture diagrams or editable flowcharts | Zero-dep HTML / Free Excalidraw MCP; Node.js 18+ for optional `Archify` |
| **Research MCP Helpers** | [research-tools/](./research-tools/README.md) | High-stakes web scraping or cross-platform video transcript extraction | Optional free-tier MCP accounts (`Firecrawl`, `Supadata`) |
| **Google Colab Cloud GPU** | [colab-gpu/](./colab-gpu/README.md) | Offloading heavy ML, simulation, or rendering work to cloud NVIDIA GPUs | Paid Google AI Pro/Ultra plan + Python + `uv` (`uvx`) |
| **AI Evals & Quality Gates** | [ai-evals/](./ai-evals/README.md) | Apps calling an AI/LLM at runtime (RAG / document Q&A, chatbots, AI extractors) | Pure Markdown + JSON template (plus your app's own test runner/SDK) |
| **Private Context Hub** | [context-hub/](./context-hub/README.md) | Running a separate private personal/career Context Hub repo alongside your app repos | Pure Markdown + Git (private GitHub repo; project-only `context-hub-sync` skill) |
| **Cross-Harness Mirror Sync** | [cross-harness-sync/](./cross-harness-sync/README.md) | Deterministically mirroring universal skills or global preferences across Antigravity, Claude Code, and Codex with `LF`/SHA-256 parity checks | Python 3.10+ stdlib (`uv run` or `python3`, zero `pip` packages) |
| **Repo Hygiene Checker** | [repo-hygiene/](./repo-hygiene/README.md) | Running deterministic read-only checks for `AGENTS.md` length, `CLAUDE.md` pointer, `.gitignore` basics, tracked `_handoffs/`, `LF`/symlinks, broken links, leaked paths, skill counts, and overdue audits (locally & on PRs) | Python 3.10+ stdlib (`uv run` or `python3`, zero `pip` packages) |
