# Optional Modular Add-Ons (`optional-modules/`)

> **Dormant by Default:** You do **not** need to install any of these modules to use **Portable AI Workspace**. Your core workspace is 100% zero-dependency plain Markdown + Git across Windows, macOS, and Linux.

Plug in an optional module **only** inside a specific project that genuinely needs it — and unplug it cleanly anytime with zero technical debt left behind in your core!

| Module | Folder | When to Plug In | Prerequisites |
| :--- | :--- | :--- | :--- |
| **Frontend UI Anti-Slop** | [frontend-ui/](./frontend-ui/README.md) | Building interactive JS/TS web apps / PWAs and avoiding generic AI gradients/layouts | Pure Markdown (core steps); Node.js 18+/22+ for optional `impeccable` & `oxlint` |
| **Visual Architecture & Diagrams** | [visual-arch/](./visual-arch/README.md) | Generating explorable architecture diagrams or editable flowcharts | Zero-dep HTML / Free Excalidraw MCP; Node.js 18+ for optional `Archify` |
| **Research MCP Helpers** | [research-tools/](./research-tools/README.md) | High-stakes web scraping or cross-platform video transcript extraction | Optional free-tier MCP accounts (`Firecrawl`, `Supadata`) |
| **Google Colab Cloud GPU** | [colab-gpu/](./colab-gpu/README.md) | Offloading heavy ML, simulation, or rendering work to cloud NVIDIA GPUs | Paid Google AI Pro/Ultra plan + Python + `uv` (`uvx`) |

> **Local AI Note:** Dedicated local/offline AI model hosting (LM Studio, Ollama, GGUF/MLX, Pi, hardware sizing) is intentionally kept out of the core template so it can live in its own dedicated project later. Keeping your core `AGENTS.md` <=120 lines and progressively disclosed already prepares this workspace to run smoothly on local models whenever you upgrade hardware.
