---
name: interview-and-plan
description: >-
  Use automatically before implementing a new project, ambiguous feature, or
  architectural change, or when the user says "help me plan this", "ask me
  questions first", "grill me", "make a plan", or "stress-test my idea". Runs
  an iterative interview-and-plan loop that repeats until the user is fully
  satisfied before writing code.
---

# Interview and Plan (Iterative Spec Aligner)

Works identically across Google Antigravity, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and local harnesses.

## Goal

Eliminate silent guesses by resolving every open decision with the user, turning the agreed answers into a concrete plan, and looping until the user is completely satisfied — before creating or modifying project files.

> **Effort & Context-Window Heuristics *(living heuristics for both cloud and local models — subject to Mode 5 Anti-Hobbling review in `workspace-architect/SKILL.md`)*:**
> - Run interview and planning at `high` reasoning effort (see `.agents/skills/model-and-escalation-router/SKILL.md`).
> - Keep individual implementation threads below a ~150k-token "smart zone" ceiling by decomposing larger specs into self-contained tickets (or isolated parallel Git worktrees) during Phase 2.

## Protocol (Repeat Until Satisfied)

### Phase 1 — Decision-Tree Interview
1. **Read First, Ask Second (Upfront Alignment Check):** If a fact can be answered by reading the existing repository (`AGENTS.md`, `docs/`, source files), inspect the repo first instead of asking the user. When planning a new skill, optional module, or cross-doc/structural change, run a quick read-only `.agents/skills/project-alignment-audit/SKILL.md` pass upfront during planning so any pre-existing drift can be bundled cleanly before editing.
2. **Walk One Branch at a Time:** Identify unresolved decisions (scope, audience, edge cases, failure modes, data privacy, UI/UX tradeoffs, reversibility).
   - Ask **one focused question at a time** (use your harness's interactive question UI when available, or numbered plain text otherwise).
   - Always put your **recommended default first** with a 1-sentence reason.
3. **One Word for One Thing (`GLOSSARY.md` Check):** If two terms overlap (e.g., *pause* vs. *skip*, or *purpose* vs. *scope*), pause to clarify the distinction and propose recording canonical terms and banned synonyms in `docs/reference/GLOSSARY.md`.
4. **Separate Un-Grillable Visual Choices:** If a layout or visual choice is hard to decide in text, offer a tiny throwaway HTML mockup to compare before building production code.
5. **Q&A Recap Check (Before Drafting the Plan):** Briefly list each question asked alongside the exact answer understood (`Question -> What I heard`) so the user can catch any misread answer before you draft Phase 2.

### Phase 2 — Concrete Implementation Plan
Once no major open questions remain, draft a clear plan (in `docs/active/<feature>-plan.md` or your harness's reviewable plan artifact) covering:
- **Goal & Scope:** What changes, what stays untouched, and explicit non-goals.
- **User Review Required:** Any breaking changes, security/privacy tradeoffs, or Standing Rule #1 edits (`AGENTS.md`).
- **Proposed Changes:** Exact file paths marked `[NEW]`, `[MODIFY]`, or `[DELETE]` with concise summaries of what changes in each file.
- **Verification Plan:** Concrete automated checks and manual steps that prove the finished work actually works.

### Phase 3 — Iterative Satisfaction Loop
1. Invite the user to challenge, edit, or comment on any part of the plan.
2. If the user raises *any* new question, doubt, or change request, **loop back to Phase 1** (ask targeted follow-up questions one at a time) -> update the plan -> present it again.
3. **Hard Gate:** Never write implementation code or modify project files until the user explicitly confirms they are satisfied and approves the plan.
