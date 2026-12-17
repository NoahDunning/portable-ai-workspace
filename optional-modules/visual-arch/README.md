# Optional Module: Visual Architecture & Editable Diagrams

Helpful when onboarding onto an unfamiliar codebase, explaining software architecture on your resume/portfolio, or visualizing user flows.

## Option 1: Zero-Dependency Static HTML Diagrams (Works Everywhere Today)

Ask your AI agent to generate a self-contained single-file HTML/SVG diagram inside `docs/reference/` (or embed Mermaid diagrams directly inside Markdown `README.md` / `docs/reference/architecture.md`, which GitHub renders natively!). Zero installs required on Windows, macOS, or Linux.

## Option 2: Excalidraw MCP (Free, Editable Drag-and-Drop Diagrams)

- Lets your AI draw editable architecture diagrams and flowcharts you can drag and tweak yourself — works on free Excalidraw accounts (no login required).
- Setup reference: `https://mcpservers.org/servers/excalidraw-app-demo-mcp` (or built-in connector in Claude).
- **Pro Tip:** Keep a tiny `docs/reference/diagram-conventions.md` specifying your preferred box colors (e.g., blue for decisions, red for blocked/rejected paths) so all diagrams match.

## Option 3: `tt-a1i/archify` (Interactive Codebase Maps)

- **Repo:** `https://github.com/tt-a1i/archify` (Apache 2.0 / MIT).
- **Prerequisite:** Requires **Node.js 18+**.
- Converts a repository or spec into an interactive, explorable HTML architecture diagram (great for visual learners). Audit `SKILL.md` and permissions before installing per `.agents/skills/security-audit/SKILL.md`.
