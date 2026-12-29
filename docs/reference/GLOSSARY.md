# Glossary — One Word for One Thing (`GLOSSARY.md`)

> **Why this file exists:** AI models love inventing 5 different words for the same concept (for example: calling one feature `pause`, `hold`, `freeze`, and `skip` across different files). Defining canonical terms and **banned synonyms** here prevents subtle bugs and confusion.
>
> Whenever you spawn a new project from this template, add that project's domain terms right below!

## Core Workspace Terms

| Canonical Term | Exact Meaning | Banned / Avoided Synonyms |
| :--- | :--- | :--- |
| **Model** | The underlying AI neural network (e.g., a frontier reasoning model or local open-weights model) that predicts text. Cannot touch files or run commands alone. | "the app", "the agent" (when referring strictly to weights) |
| **Harness** | The application wrapping a model that supplies tools (`read`, `write`, `terminal`, `browser`, `MCP`), loads `AGENTS.md`, and manages the agent loop (e.g., Antigravity, Claude Code, Codex, Cursor, Pi — an open-source local coding agent CLI). | "the LLM" |
| **Rule (`AGENTS.md`)** | Always-on repository instruction file loaded automatically at session start. Must stay thin (<=120 lines). | "encyclopedia", "mega-prompt" |
| **Skill (`SKILL.md`)** | On-demand modular playbook stored in `.agents/skills/<name>/SKILL.md`. Only its short `name` and `description` load upfront (progressive disclosure). | "custom bot", "standalone agent" |
| **Context Rot** | Measurable drop in AI accuracy and rule obedience as conversation history or prompt length grows — occurring long before the advertised token limit. | — |
| **Feed-Forward Guide** | Context curated *before* the AI acts (`AGENTS.md`, `GLOSSARY.md`, active plans, skills). | — |
| **Feedback Sensor** | Objective check run *after* the AI acts (tests, linters, typecheckers, browser QA, Two-Desk Fresh Review, two-pass security audit, 4-layer alignment audit). | — |
| **Sample Data (`data/sample/`)** | Fake, sanitized demo datasets safe to commit publicly to GitHub so anyone cloning a repo can test an app. | "test prod data" |
| **Private Data (`data/private/`)** | Real personal or financial numbers strictly blocked by `.gitignore` and backed up privately outside public Git (e.g., OneDrive or personal server). | "local sample data" |
| **PWA** | *Progressive Web App* — a standard browser web app that runs on Windows, macOS, Linux, and phones (and can be pinned to a phone home screen like a native app). | — |

## Project-Specific Domain Terms (Customize Per Spawned App)

| Canonical Term | Exact Meaning | Banned / Avoided Synonyms |
| :--- | :--- | :--- |
| *Example: Envelope* | *Budget category holding allocated monthly funds* | *bucket, jar, pot (unless explicitly defined separately)* |
