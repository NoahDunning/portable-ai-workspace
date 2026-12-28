# ADR-0001: Plain-Markdown Cross-Harness & Cross-OS Workspace Architecture

- **Date:** 2026-12-16
- **Status:** Accepted
- **Deciders:** Noah Dunning

## Context (The Problem)

AI coding assistants evolve rapidly, retire models frequently, and each vendor ships slightly different configuration conventions. At the same time, empirical software engineering research (`arXiv:2602.11988`, Chroma *Context Rot*, *SlopCodeBench*) shows that bloated instruction files hurt coding accuracy and raise costs, while unverified AI code rapidly accumulates maintainability debt. We needed a single workspace architecture that:

1. Works identically across **Windows, macOS, and Linux** with zero mandatory runtime installs (no Python/Node required in the core).
2. Transfers cleanly across **Google Antigravity, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and local harnesses**.
3. Serves both technical learners wanting full transparency and non-technical users needing an optional simplified entry layer.

## Decision (What We Chose)

Build the workspace around **open plain-Markdown standards** and **Harness Engineering (Feed-Forward Guides + Feedback Sensors)**:

- **`AGENTS.md` (<=120 lines)** as the single canonical routing map + **1-line `CLAUDE.md` (`@AGENTS.md`)** pointer (avoiding Windows symlinks since `core.symlinks=false` on standard Windows setups).
- **9 zero-dependency, auto-triggering skills** under `.agents/skills/*/SKILL.md` with natural-speech trigger descriptions (`evidence-based-research`, `interview-and-plan`, `project-alignment-audit`, `workspace-architect`, `tdd-and-minimal-code`, `deslop-and-review`, `verify-work`, `security-audit`, `onboard-workspace`), plus optional plain-copy global mirroring across harnesses.
  - *Amendment (2026-12-24):* Expanded to **10** core skills with `model-and-escalation-router` (added in PR #14).
  - *Amendment (2026-12-27):* Expanded to **11** core skills with `project-research-lookup`.
- **Workbench Scope Boundary:** Designed to make building any structured project with AI easier — engineered for software first — while explicitly keeping personal life/habit trackers and private context outside the public template.
- **Lifespan-sorted `docs/`** (`active/`, `decisions/`, `reference/`, `archive/` stamped `ARCHIVED — DO NOT FOLLOW`).
- **Dual-Mode front door** (`START-HERE.md` + zero-install offline `guide.html` with a live Simple <-> Full X-Ray switch).
- **Strict data privacy boundary** (`data/sample/` tracked in Git vs. `data/private/` gitignored for private backups).

## Why (Rationale & Rejected Alternatives)

- **Rejected Giant Single Mega-Folder (all life + code in one root):** Violates per-project scoping, triggers attention dilution/bloat when harnesses walk up ancestor directories, and risks leaking private personal data into public GitHub repos.
- **Rejected Symlinks (`CLAUDE.md -> AGENTS.md`):** Fails on Windows without Admin/Developer Mode, breaking adoption for non-technical users.
- **Rejected Paid Hosted SaaS Wrappers & Proprietary Chat Memory:** Creates vendor lock-in and recurring cost; plain Git + GitHub Template + ZIP download is $0 and migrates cleanly to self-hosted servers later.
- **Rejected Installing Overlapping Upstream Skill Bundles Wholesale:** Distilling non-overlapping clean-room skills prevents rule collisions, bloat, and supply-chain surprises while preserving clear copyright ownership.

## Consequences (Tradeoffs & Guardrails)

- **Upsides:** Zero lock-in, $0 infrastructure cost, fast context loading, and instant sharing via GitHub Template or ZIP download.
- **Tradeoffs:** Language-specific linters/test runners (`oxlint`, `pytest`, etc.) must be added per spawned project rather than globally; requires a periodic 6-month Anti-Hobbling audit to prune rules that smarter future models no longer need.
- **Reversibility:** Two-way door — plain Markdown files can be restructured or migrated to any future tool or server without rewriting application code.
