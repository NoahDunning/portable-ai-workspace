# Portable AI Workspace

A **zero-dependency, cross-OS (Windows, macOS, Linux), model-agnostic AI software workspace template** built on open plain-Markdown standards (`AGENTS.md` + `.agents/skills/`). Designed so any AI coding harness follows rigorous engineering discipline automatically, while offering a switchable **Simple Mode** for non-technical friends and a **Full X-Ray Mode** for developers.

> **Notice for Recruiters & Hiring Managers:** This repository is published under the [PolyForm Noncommercial License 1.0.0](./LICENSE) with an explicit **Candidate Evaluation Permission** — recruiters, hiring managers, and interviewers are explicitly permitted to view, clone, and run this repository (and any spawned portfolio apps) locally solely to evaluate **Noah Dunning** as a job candidate.

---

## Why This Architecture Exists (Research-Backed Harness Engineering)

Modern AI coding performance is driven by **`Agent = Model + Harness`** — pairing **Feed-Forward Guides** (what the model sees before acting) with **Feedback Sensors** (automated verification after acting):

- **Thin Root Router (`AGENTS.md` <= 120 lines):** Empirical software engineering research (*ETH Zurich, `arXiv:2602.11988`*) demonstrated that verbose or auto-generated context files *decrease* task success and add 20%+ token cost, whereas concise, hyper-specific operational maps reduce median runtime by ~28.6% (*Lulla et al., `arXiv:2601.20404`*).
- **Progressive Disclosure via Open Skills (`.agents/skills/`):** Keeps context tight against *Context Rot* (Chroma 2025) and *Lost in the Middle* (Liu et al. 2024) by loading playbooks only when triggered.
- **Deterministic Checks Over Prose:** Empirical benchmarks (*SlopCodeBench*, *AIDev*) show iterative agent code accumulates verbosity and smells without automated verification. Coding style standards are enforced in a fresh **Two-Desk Review** (Spec Reviewer + Standards Reviewer) rather than stuffing long "don't" lists into the implementer's context.
- **Built-In Anti-Hobbling Maintenance:** Includes a 6-month A/B audit (*With Skill vs. Without Skill*) and Constraints Audit so legacy workarounds never hobble smarter future models.
- **Zero Lock-In & Zero Windows Traps:** Pure Markdown + Git (`.gitattributes` enforcing `LF`), zero symlinks (`core.symlinks=false` safe), and zero mandatory Node.js/Python/Bash scripts in the core.

```mermaid
flowchart TD
    U["User (Windows / macOS / Linux)"] --> M1["Full X-Ray Mode (VS Code / Antigravity Software Eng Layout)"]
    U --> M2["Optional Simple Wrapper (START-HERE.md + guide.html + Knowledge Work Layout)"]
    M1 --> R["Canonical Plain-Markdown Git Workspace"]
    M2 --> R
    R --> G["Feed-Forward Guides (Thin AGENTS.md + Lifespan docs/ + GLOSSARY.md + 8 Auto-Trigger Skills)"]
    R --> S["Feedback Sensors (TDD, Two-Desk Fresh Review, Proof-Before-Done, Two-Pass Security Audit)"]
    G --> H["Any AI Harness (Antigravity, Claude Code, Codex, Cursor, Copilot, Local Pi)"]
    S --> H
```

---

## Quick Start

- **For Non-Technical Friends (Zero Git Required):** Click **Code -> Download ZIP** on GitHub, unzip anywhere, and open **`START-HERE.md`** or double-click **`guide.html`** in your browser (flip the top switch to **Simple Mode**).
- **For Developers & New Projects:** Click **Use this template** on GitHub (or `git clone`), open the folder in your AI coding harness (Google Antigravity, Claude Code, Codex, Cursor, or VS Code), and say *"Help me set this up"* or state what you want to build in plain English.

---

## Cross-Harness & Cross-OS Compatibility

| AI Tool / Harness | Root Entrypoint | Skills Discovery | Works Out of the Box? |
| :--- | :--- | :--- | :---: |
| **Google Antigravity** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **Claude Code** | `CLAUDE.md` (`@AGENTS.md` 1-line pointer — works on old & new versions) | `.agents/skills/` + `CLAUDE.md` | Yes |
| **OpenAI Codex / ChatGPT Desktop** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **Cursor** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **GitHub Copilot** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **Local Harnesses (`Pi` / LM Studio)** | `AGENTS.md` (plain Markdown) | Folder-based `SKILL.md` | Yes |

---

## What's Inside

- `START-HERE.md` & `guide.html` — Dual-mode entry point (offline visual dashboard with live **Simple Mode <-> Full X-Ray Mode** switch and copy-paste starter prompts).
- `AGENTS.md` & `CLAUDE.md` — Thin canonical router + 1-line cross-harness pointer.
- `.agents/skills/` — **8 zero-dependency auto-triggering skills** with natural-speech triggers:
  1. `evidence-based-research` — Cross-verified, anti-echo-chamber multi-source research (4-bucket report + Audit Queue) and single-source Congruence Audits (*"does this video/article hold up?"*).
  2. `design-interview` — Portable spec & decision-tree interviewer (defers cleanly to native `/grill-me` on Antigravity).
  3. `workspace-architect` — Lifespan doc hygiene, **Level Set** (*"what's going on here again?"*), **Safe Migration Mode** (`legacy/` quarantine for existing messy setups), **Post-Workflow Retro & Skillify**, **Walk Test**, **Markdown Mutation Test**, and **6-Month Anti-Hobbling A/B Audit**.
  4. `tdd-and-minimal-code` — Test-first vertical slices, YAGNI minimalism, and root-cause debugging.
  5. `deslop-and-review` — **Two-Desk Fresh Review** (Spec Reviewer + Standards & Smells Reviewer).
  6. `verify-work` — Proof-before-done checks, per-app verification generator, **Merge Danger** card, and automatic finished-plan archive prompt.
  7. `security-audit` — Two-pass adversarial security review + third-party `SKILL.md` supply-chain audit.
  8. `onboard-workspace` — Guided plain-English setup checking Local Agent Harness vs. Web Chat (with honest upsides/downsides), Safe Migration for messy folders, and Simple vs. Full depth preference.
- `docs/` — Lifespan-sorted documentation (`active/`, `decisions/`, `reference/` including `GLOSSARY.md`, and `archive/` stamped `ARCHIVED — DO NOT FOLLOW`).
- `data/sample/` vs. `data/private/` — Built-in separation keeping public demo data on GitHub while `.gitignore` blocks real personal numbers.
- `optional-modules/` — Dormant plug-in guides (Frontend UI anti-slop, Visual Architecture/Excalidraw, Research MCPs, Google Colab GPU) kept strictly out of the zero-dependency core.

---

## License & Attribution

- **License:** [PolyForm Noncommercial License 1.0.0](./LICENSE) + explicit **Candidate Evaluation Permission** for recruiters and hiring managers. Personal, hobby, educational, and noncommercial use by individuals and friends is freely permitted; commercial use requires permission.
- **Attribution:** All files in this repository are clean-room original works inspired by open-source pioneers, peer-reviewed research, and community educators — see [ATTRIBUTION.md](./ATTRIBUTION.md) for full credit.
