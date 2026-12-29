# Under the Hood: Workspace Architecture (`Feed-Forward Guides + Feedback Sensors`)

This document is the full technical explainer behind **Portable AI Workspace**. If you just want the plain-English quick start, read [README.md](../../README.md) or [START-HERE.md](../../START-HERE.md).

## Scope & Workbench Philosophy

Portable AI Workspace is a **workbench for building structured projects with AI** (apps, websites, scripts, research reports, or plans) — engineered to build **software** best while remaining approachable for non-code projects. Personal habit trackers, daily life notes, and private personal data stay out of this template (they live in a private personal repo or in a dedicated app built *using* this workbench).

---

## Why This Architecture Exists (Empirical Research Receipts)

AI coding reliability is driven by **`Agent = Model + Harness`** — pairing **Feed-Forward Guides** (curated context the model reads before acting) with **Feedback Sensors** (objective checks after acting):

- **Thin Root Router (`AGENTS.md` <= 120 lines):** Empirical software engineering research (*ETH Zurich, `arXiv:2602.11988`*) showed that verbose or auto-generated context files *decrease* task success and add 20%+ token overhead, whereas concise, hyper-specific operational maps reduce median runtime by ~28.6% (*Lulla et al., `arXiv:2601.20404`*).
- **Progressive Disclosure via Open Skills (`.agents/skills/`):** Only short `name` + `description` metadata loads at startup; full playbooks load strictly when triggered — protecting against *Context Rot* (Chroma 2025) and *Lost in the Middle* (Liu et al. 2024).
- **Explicit Markdown Routing Over Naive Vector RAG:** Embedding search confuses antonyms with synonyms and separates short notes by thin margins. Human-readable routing tables and relative file paths let any model navigate deterministically.
- **Deterministic Checks Over Long "Don't" Lists:** Benchmarks (*SlopCodeBench*, *AIDev*) show iterative agent code accumulates verbosity and smells without automated verification. Coding-style enforcement lives in automated checks and a fresh **Two-Desk Review** (Spec Reviewer + Standards Reviewer) rather than bloating `AGENTS.md`.
- **Structural Transfer Across Models:** Research (*Hugging Face Meta-Harness, `arXiv:2603.28052`*) showed that structural harness rules, folder contracts, and deterministic checks transfer across models cleanly, whereas model-specific prompt hacks break when models change.
- **Built-In Anti-Hobbling Maintenance:** Periodic 6-month A/B audits (*With Skill vs. Without Skill*) and Constraints Audits prune outdated workarounds so legacy babysitting never hobbles smarter future models.

```mermaid
flowchart TD
    U["`Builder
Win / Mac / Linux`"] --> M1["`Full X-Ray Mode
VS Code / Eng Layout`"]
    U --> M2["`Simple Mode
guide.html / Knowledge`"]
    M1 --> R["`Plain-Markdown Git Repo
Zero Lock-In`"]
    M2 --> R
    R --> G["`Feed-Forward Guides
AGENTS.md + 11 Skills`"]
    R --> S["`Feedback Sensors
Tests, Review, Audits`"]
    G --> H["`Any AI Harness
Switch Models Anytime`"]
    S --> H
```

---

## Cross-Harness & Cross-OS Compatibility

| AI Tool / Harness | Root Entrypoint | Skills Discovery | Works Out of the Box? |
| :--- | :--- | :--- | :---: |
| **Google Antigravity** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **Claude Code** | `CLAUDE.md` (`@AGENTS.md` 1-line pointer — works on old & new versions) | `.agents/skills/` + `CLAUDE.md` (native project dir is `.claude/skills/`) | Yes |
| **OpenAI Codex / ChatGPT Desktop** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **Cursor** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **GitHub Copilot** | `AGENTS.md` (native) | `.agents/skills/*/SKILL.md` | Yes |
| **Local Harnesses (`Pi` open-source coding CLI / LM Studio)** | `AGENTS.md` (plain Markdown) | Folder-based `SKILL.md` | Yes |

See [cross-harness-guide.md](./cross-harness-guide.md) for optional global skill mirroring across harnesses, multi-account Git `includeIf` isolation, and why `.git` folders must stay outside cloud-sync drives.

---

## 11 Core Auto-Triggering Skills (`.agents/skills/`)

1. **`evidence-based-research`** — Cross-verified, anti-echo-chamber multi-source research (independent-source counting, Audit Queue, Out-of-Scope Parking Lot, publish-ready `ATTRIBUTION.md`) plus single-source Congruence Audits.
2. **`interview-and-plan`** — Unified iterative Q&A and concrete implementation planning loop repeating until the user confirms full satisfaction (works identically across all harnesses).
3. **`project-alignment-audit`** — Read-only 4-layer drift check (Scope & Purpose, Docs vs. Reality & broken links, `GLOSSARY.md` naming, Repo Hygiene) with approval gate before any fix.
4. **`workspace-architect`** — Lifespan doc hygiene, **Level Set** (*"what's going on here again?"*), **Safe Migration Mode** (`legacy/` quarantine), **Post-Workflow Retro & Skillify**, **Walk & Mutation Tests**, and **6-Month Anti-Hobbling A/B Audit**.
5. **`tdd-and-minimal-code`** — Test-first vertical slices, YAGNI minimalism ladder, and root-cause debugging.
6. **`deslop-and-review`** — **Two-Desk Fresh Review** (Desk 1 Spec Reviewer + Desk 2 Standards & Code Smells Reviewer).
7. **`verify-work`** — Proof-before-done execution checks, per-project `verification.md`, **Merge Danger** card, safe Git feature-branch PR & local sync handoff, and automatic finished-plan archive prompt.
8. **`security-audit`** — Two-pass adversarial vulnerability/privacy review plus mandatory third-party `SKILL.md` supply-chain check.
9. **`onboard-workspace`** — Guided plain-English setup checking Local Agent Harness vs. Web Chat, Safe Migration routing, Simple vs. Full depth preference, and optional global skill mirroring.
10. **`model-and-escalation-router`** — Machine-agnostic 3-layer execution ladder (deterministic scripts -> local AI with Hard Tool Air-Gap -> PII-sanitized cloud escalation), pluggable runtime AI adapter rule (`AI_PROVIDER=local|cloud`), and living reasoning-effort heuristics.
11. **`project-research-lookup`** — Read-only lookup against a user-configured research inbox (`index.md`, `by-project/<slug>.md`, `unmatched-ideas.md`, `low-signal-log.md`) with a quiet 2-line chat-start notice, explicit separation of unverified local triage from cloud-verified findings, and zero auto-edits.

---

## Shared Repo Memory vs. Personal External Memory

- **Inside This Repo (Shared Truth):** `AGENTS.md`, `GLOSSARY.md`, `docs/decisions/`, `docs/reference/`, `.agents/skills/`, and `data/sample/`. Every branch, collaborator, or reviewer sees the exact same clean project truth.
- **Outside This Repo (Personal / Cross-Branch State):** Personal notes, multi-branch scratchpads, and raw private datasets belong in a separate private context hub (or gitignored `personal/` / `data/private/` backed up outside public Git).

## Cross-OS Portability Rules (Windows, macOS, Linux)

1. **Zero-dependency core:** Pure Markdown + Git + single-file HTML — no Node.js, Python, or Bash required to open and use the workspace.
2. **Zero symlinks:** Windows blocks symlinks without Admin/Developer Mode (`core.symlinks=false`); use plain-text `@AGENTS.md` pointers and plain file copies instead.
3. **Forced `LF` line endings (`.gitattributes`):** Eliminates cross-OS CRLF diffs and broken scripts.
4. **No Unix-only `.sh` hooks in shared templates:** Hook runners differ across OSes (`cmd /c` on Windows vs. `sh -c` on Unix). Keep shared automation in platform-neutral project tooling when a project needs it.
5. **Relative forward-slash paths only:** Never hardcode `C:\Users\...` or `/Users/...`.
