---
name: design-interview
description: >-
  Use automatically before implementing a new project, ambiguous feature, or
  architectural change, or when the user says "help me plan this", "ask me
  questions first", "stress-test my idea", or "interview me about this design".
  Resolves hidden edge cases one decision at a time before writing code.
---

# Design Interview (Portable Spec Aligner)

> **Harness Coordination Note:** If you are running inside **Google Antigravity** and the user explicitly invoked native `/grill-me`, defer seamlessly to Antigravity's built-in `/grill-me` workflow without repeating questions. On **Claude Code, Codex, Cursor, Copilot, or any other harness** (or when auto-triggered on an ambiguous request), execute this interview directly.

## Goal

Eliminate "silent guesses" by walking down the decision tree of a feature or plan until every unresolved branch is settled — *before* creating code files.

## Protocol

1. **Facts Are Your Job; Decisions Are the User's:**
   - If a question can be answered by reading the existing repository (`AGENTS.md`, `docs/`, source files), **read the codebase first** instead of asking the user.
2. **Walk the Decision Tree One Branch at a Time:**
   - Identify unresolved decisions (scope, edge cases, failure modes, data privacy, UI/UX tradeoffs, reversibility).
   - Ask **one focused question at a time** (or a single compact batch only if questions are completely independent), always presenting your **recommended default first** with a 1-sentence *why*.
3. **One Word for One Thing (`GLOSSARY.md` Check):**
   - If the user introduces two overlapping concepts (for example, *pause* vs. *skip*, or *envelope* vs. *sinking fund*), stop immediately and clarify the exact distinction.
   - Propose adding canonical terms and banned synonyms to `docs/reference/GLOSSARY.md`.
4. **Separate Un-Grillable Visual Choices:**
   - If a choice is purely visual/UX and hard to settle in text, offer a tiny throwaway HTML mockup/wireframe to pick from before building production code.
5. **Produce a Crisp Spec & Handoff:**
   - Once no major open questions remain, summarize the agreed decisions, key seams/test boundaries, and non-goals in `docs/active/<feature>-plan.md` (if multi-step) and wait for explicit user approval before writing implementation code.
