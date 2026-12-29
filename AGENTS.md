# AGENTS.md — Portable AI Workspace Router

> **Standing Rule #1:** Ask the user for explicit approval before editing this root `AGENTS.md` file. Keep this file thin (<=120 lines) — **route, do not contain**.

## Purpose

A cross-OS (Windows, macOS, Linux), model-agnostic project workspace template built on plain Markdown (`AGENTS.md` + `.agents/skills/`) — designed to make building structured projects with AI faster and more reliable (engineered for software first; not a personal life/habit OS) while letting you switch AI harnesses anytime. Customize this one-sentence summary and the Commands block below whenever spawning a new project.

## Commands

```text
# Replace placeholders below with exact commands for each spawned project:
# Install: <e.g., npm install / uv sync>
# Test:    <e.g., npm test / pytest>
# Lint:    <e.g., npm run lint / ruff check .>
# Verify:  See docs/reference/verification.md (created per project)
```

## Non-Negotiable Guardrails

1. **Secrets & Privacy:** Never commit secrets, API keys, `.env`, `data/private/`, or `personal/` files. Keep public demo datasets strictly in `data/sample/`.
2. **Safe Mutations & Git:** Never push directly to `main`. Before reorganizing or overwriting existing files, show a read-only dry-run proposal and wait for approval.
3. **Single Source of Truth:** One fact, one home. Link to canonical files instead of copying rules across files.
4. **Shared vs. Personal Memory:** Durable project truth (`AGENTS.md`, `docs/decisions/`, `docs/reference/GLOSSARY.md`) lives in the repo. Personal/cross-branch scratch notes stay outside (in gitignored `personal/` or an external context hub).
5. **Execution Discipline:** Default to single-agent execution. Use subagents only for read-only research/review or strictly isolated, non-overlapping folders.
6. **Code Comments:** Explain *why* non-obvious decisions exist; never add redundant line-by-line narration. Keep detailed coding-style checks in the fresh Standards Review pass, not here.
7. **Plain-English Clarity:** Explain technical concepts clearly without hiding real paths or mechanics. If the user asks *"wait what?"* or *"explain in plain English"*, immediately translate using `docs/reference/GLOSSARY.md`.
8. **Skill Supply-Chain Safety:** Never install or run third-party skills/MCPs without verifying the exact repo owner and reading the full `SKILL.md` and scripts first.
9. **Post-Work Hygiene:** Before suggesting a GitHub push/PR or declaring a multi-step task or chat finished (nothing pending), automatically run a compact retro (what worked, friction, and optional rule/skill proposals under a numbered `Do you want to codify:` header — never auto-applying) — refresh it at true chat closeout if new work, live tests, or user corrections happen after an earlier pre-PR retro — offer to archive finished plans from `docs/active/` to `docs/archive/`, and at true closeout (PR merged, zero pending) offer to archive the chat.
10. **Self-Contained Terminal Commands:** Always start every copy-paste terminal command block meant for the user with `cd <repo-path>` (or use full paths) so commands run cleanly from any freshly opened terminal window.
11. **Track Pending User Actions:** Whenever you ask the user to perform a manual step (approval, terminal command, PR push/merge, or cross-repo handoff) or offer an optional proposal (rule/skill edit, follow-up, or parking decision), carry a compact `Pending on You` checklist at the end of subsequent replies — explicitly split into **Optional** first and **Required (Next)** at the bottom of the checklist (above the 1-line `Model/Effort Tip:`, each in strict dependency order) — until the user confirms each item is done, parked, or skipped, and read-only verify any locally checkable step (e.g., `git status`/branch/log or mirrored file hashes) before clearing it.
12. **Proactive Model & Effort Tips:** On Turn 1, at phase transitions (Planning -> Implementation -> Review), or whenever the active model/effort is clearly overkill/underpowered (skip repeating on routine mid-phase turns), append a 1-line `Model/Effort Tip:` at the end of your reply (see `.agents/skills/model-and-escalation-router/SKILL.md`).

## Routing Table

| Task / Intent | Read First | Skip |
| :--- | :--- | :--- |
| First-time setup or cleaning an existing messy workspace | `.agents/skills/onboard-workspace/SKILL.md` | `docs/archive/`, `optional-modules/` |
| Choosing script vs. local AI vs. cloud model, effort tier, escalating, or de-escalating | `.agents/skills/model-and-escalation-router/SKILL.md` | `docs/archive/` |
| Deep research, analyzing playlists/videos/papers, or auditing a new source against prior findings | `.agents/skills/evidence-based-research/SKILL.md` | `docs/archive/` |
| Checking unread project research updates, local `_handoffs/`, or newer global standards at chat start | `.agents/skills/project-research-lookup/SKILL.md` | `docs/archive/` |
| Planning a new project, ambiguous feature, or architecture change | `.agents/skills/interview-and-plan/SKILL.md` | `docs/archive/` |
| Checking if docs, scope, links, and repo files are aligned | `.agents/skills/project-alignment-audit/SKILL.md` | `docs/archive/` |
| Implementing features or fixing bugs | `.agents/skills/tdd-and-minimal-code/SKILL.md` + `docs/reference/GLOSSARY.md` | `docs/archive/`, `optional-modules/` |
| Reviewing finished code or cleaning AI slop | `.agents/skills/deslop-and-review/SKILL.md` (run in fresh pass) | Implementer scratch history |
| Proving a build works, checking merge safety, or pushing a PR | `.agents/skills/verify-work/SKILL.md` | `docs/archive/` |
| Security check, publishing to GitHub, or auditing a skill | `.agents/skills/security-audit/SKILL.md` | `docs/archive/` |
| Reorganizing folders, Level Set (*"what's going on?"*), Walk/Mutation Test, or 6-month Anti-Hobbling audit | `.agents/skills/workspace-architect/SKILL.md` | `docs/archive/` |
| Active in-flight plans | `docs/active/` | `docs/archive/` (`ARCHIVED — DO NOT FOLLOW`) |
| Past architectural choices (*what + why*) | `docs/decisions/` | `docs/archive/` |
| Architecture, terminology glossary, and cross-harness switching | `docs/reference/` | `docs/archive/` |
| Sample vs. private app data contract | `data/sample/README.md` & `data/private/README.md` | Never expose `data/private/` |
| Optional add-ons (Frontend UI, Diagrams, Research Tools, Colab GPU, AI Evals, Context Hub, Cross-Harness Sync, Repo Hygiene) | `optional-modules/README.md` | Do not load unless project needs it |
