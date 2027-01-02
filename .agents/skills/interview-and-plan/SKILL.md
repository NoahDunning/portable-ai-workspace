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

> **When to Require vs. Skip This Loop:**
> - **Require full loop:** New repos, new feature slices, ambiguous work, or post-major-architecture changes.
> - **Skip the Q&A loop (keep the dry-run diff approval gate):** Pre-audited, deterministic bugfix or sync PRs where every requirement and file change is already settled.
> - **No Premature Repo Spawn:** Capture and vet new project ideas in a brief/doc before creating an empty GitHub repo; only spawn from the workspace template (and run Day-1 scaffolding cleanup per `onboard-workspace`) once Slice 1 is ready to build.

> **Effort & Context-Window Heuristics *(living heuristics for both cloud and local models — subject to Mode 5 Anti-Hobbling review in `workspace-architect/SKILL.md`)*:**
> - Run interview and planning at `high` reasoning effort (see `.agents/skills/model-and-escalation-router/SKILL.md`).
> - Keep individual implementation threads below a ~150k-token "smart zone" ceiling by decomposing larger specs into self-contained tickets (or isolated parallel Git worktrees) during Phase 2. When a live-ops or research thread approaches ~150k tokens and pivots into a multi-file feature PR, pause and offer a fresh feature-branch chat handoff instead of bolting the PR onto the same thread.

## Protocol (Repeat Until Satisfied)

### Phase 1 — Decision-Tree Interview
1. **Read First, Ask Second (Startup Gate, Sibling Check & Author-Neutrality):**
   - **Holistic Multi-Quote / Multi-Point Reading:** Read **all** quoted replies and inline comments in a user turn holistically before answering or editing, because later quotes often clarify, resolve, or override earlier ones.
   - **Startup Prerequisite Gate:** Check `_handoffs/<slug>/` (if present/configured) and the project's active roadmap/plan docs for open **P0 blockers**. If any exist, stop and ask the user to pick: `[1] Finish prerequisite first (Recommended)` vs. `[2] Override and proceed`.
   - **Author-Neutrality & Disk Re-Read:** Treat all prior claims — human, prior AI, or external source — as unverified hypotheses; verify against disk, Git history, and tests, and re-read target config/doc files from disk before editing if another session may have merged changes.
   - **Inspect Repo & Sibling Repos Read-Only:** Check `AGENTS.md`, `docs/`, source files, and sibling repositories in the user's parent projects folder (read-only) before designing shared plumbing or schemas from scratch. When planning a new skill, optional module, or cross-doc/structural change, run a quick read-only `.agents/skills/project-alignment-audit/SKILL.md` pass upfront during planning so any pre-existing drift can be bundled cleanly before editing.
2. **Walk One Branch at a Time (3-Layer Split + Steelman & Stress-Test):**
   - Identify unresolved decisions (scope, audience, edge cases, failure modes, data privacy, UI/UX tradeoffs, reversibility).
   - **Universal 3-Layer AI Execution Split + Poteto Pyramid:** Explicitly classify each part of the work across **Layer 0** (deterministic script/SQL/CI), **Layer 1** (local private AI), and **Layer 2** (sanitized cloud) — applying universally across coding, research, audits, and personal ops — paired with the Poteto Pyramid (do not build scripts for true one-offs).
   - **Steelman & Stress-Test:** Explicitly steelman competing alternatives and stress-test edge cases and failure modes before locking the plan.
   - Ask **one focused question at a time** (use your harness's interactive question UI when available, or numbered plain text otherwise), and never bundle two independent choices (e.g., scan depth and batch size) into a single combo option.
   - **Plain-English Concrete Examples First:** Lead every interview question with (a) a 2-sentence plain-English *"what this actually does"* setup, (b) a concrete everyday example of the tradeoff, and (c) exact CLI flags, SQL table names, or schemas placed underneath as technical detail rather than upfront jargon.
   - Always put your **recommended default first** with a 1-sentence reason.
3. **One Word for One Thing (`GLOSSARY.md` Check):** If two terms overlap (e.g., *pause* vs. *skip*, or *purpose* vs. *scope*), pause to clarify the distinction and propose recording canonical terms and banned synonyms in `docs/reference/GLOSSARY.md`.
4. **Separate Un-Grillable Visual Choices:** If a layout or visual choice is hard to decide in text, offer a tiny throwaway HTML mockup to compare before building production code.
5. **Q&A Recap Check (Before Drafting the Plan):** Briefly list each question asked alongside the exact answer understood (`Question -> What I heard`) so the user can catch any misread answer before you draft Phase 2.

### Phase 2 — Concrete Implementation Plan
Once no major open questions remain, draft a clear plan (in `docs/active/<feature>-plan.md` or your harness's reviewable plan artifact) covering:
- **Goal & Scope:** What changes, what stays untouched, and explicit non-goals.
- **User Review Required:** Any breaking changes, security/privacy tradeoffs, or Standing Rule #1 edits (`AGENTS.md`).
- **Bounded Two-Way Dependency Triggers (Cross-Repo Changes):** Record upstream blockers and downstream consumers, bounded by 3 hard circuit breakers so cross-repo improvements converge in 1 hop instead of looping:
  1. *Upstream -> Downstream:* Non-forcing handoff notices (`_handoffs/<slug>/`) or immutable Git tags (`@v0.1.0`).
  2. *Downstream -> Upstream:* Trigger **only** for a **Real Bug / Security Hole** OR **Rule of Two** (solved real pain in >=2 projects).
  3. *One-Hop Stop Rule + Scheduled Sweep:* Stop after 1 hop; non-urgent polish waits for periodic sweeps.
- **Single-Concern Live Infra/GUI PRs:** Split live Docker, infrastructure, or desktop-GUI changes into smaller single-concern PRs (for example, one PR for container/network hardening and a separate PR for OS launcher scripts) instead of bundling 5+ live stateful subsystems into one PR.
- **Proposed Changes:** Exact file paths marked `[NEW]`, `[MODIFY]`, or `[DELETE]` with concise summaries of what changes in each file.
- **Verification Plan:** Concrete automated checks and manual steps that prove the finished work actually works.

### Phase 3 — Iterative Satisfaction Loop
1. Invite the user to challenge, edit, or comment on any part of the plan.
2. If the user raises *any* new question, doubt, or change request, **loop back to Phase 1** (ask targeted follow-up questions one at a time) -> update the plan -> present it again.
3. **Hard Gate:** Never write implementation code or modify project files until the user explicitly confirms they are satisfied and approves the plan.
