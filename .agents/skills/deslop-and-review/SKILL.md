---
name: deslop-and-review
description: >-
  Use automatically after finishing code changes, before committing or opening
  a PR, or when the user says "review my code", "clean up slop", "check my
  diff", or "check architecture". Runs a Two-Desk Fresh Review (Spec Reviewer +
  Standards & Smells Reviewer).
---

# Deslop & Two-Desk Fresh Review

> **Core Rule:** Never let the bloated conversation that wrote the code blindly grade its own homework. Whenever possible, run this review in a **fresh conversation** or a **read-only reviewer subagent** inspecting strictly the Git diff against `main` plus the agreed spec.

## Desk 1 — Spec & Intent Reviewer

Compare the actual diff (`git diff main` or staged changes) against the active plan/spec and `docs/reference/GLOSSARY.md`:
1. **Missing Requirements:** Did any edge case or acceptance criterion get silently skipped?
2. **Unrequested Scope Creep:** Did the implementer invent extra features, files, or settings nobody asked for?
3. **Glossary Drift:** Are canonical domain terms used consistently (no invented synonyms)?
4. **Data Privacy Check:** Is real private data cleanly separated from `data/sample/`?

## Desk 2 — Standards, Anti-Slop & Architecture Reviewer

Hunt strictly for AI-generated slop and structural decay:
1. **Redundant Comments:** Remove line-by-line narration comments (`// increment counter`) while preserving brief comments explaining *why* non-obvious decisions exist.
2. **Abnormal Defensive Boilerplate:** Remove unnecessary `try/catch` wrappers on trusted internal paths, dead fallback branches, and abandoned workaround code left behind during debugging.
3. **Type & Safety Bypasses:** Flag lazy casts (`as any`, `# type: ignore`, disabled lint rules) used to hide real type errors instead of fixing them.
4. **Complexity & Nesting:** Simplify deeply nested conditionals with early returns or clean declarative lookup tables.
5. **Structural Smells:** Flag both extremes — (a) tangled modules where changing one feature leaks into unrelated files, and (b) over-fragmentation where understanding one simple flow requires opening 6 tiny files.
6. **Markdown & Skill Doc Slop:** When reviewing docs or skill diffs, flag over-escaped punctuation (e.g., `\$` in plain Markdown), hardcoded local machine paths (`C:\Users\...`, `/Users/...`), stale counts across `README.md` or `AGENTS.md`, and filler prose.
7. **Persisted-Path Portability:** Flag any raw OS-absolute or backslash path (`str(Path(...))`) persisted to SQLite, JSON, or config state instead of using a tested POSIX forward-slash relative-path helper (see `tdd-and-minimal-code`).

## Guardrails & Output Format

- **Single-Pass Review Cap *(living heuristic for both cloud and local models — subject to Mode 5 Anti-Hobbling review in `workspace-architect/SKILL.md`)*:** Run **one** fresh review pass (ideally cross-model or cross-lab when available) and triage findings by `frequency x severity` instead of chaining 3+ recursive AI review loops that hallucinate nitpicks.
- **Keep behavior unchanged** unless fixing an explicit bug discovered in Desk 1.
- Prefer minimal, focused cleanup edits over sweeping rewrites.
- Report findings concisely in two sections (`## Desk 1: Spec Findings` and `## Desk 2: Anti-Slop & Architecture Findings`) with exact file paths, line numbers, and concrete fixes.
- Whenever a recurring code smell could be caught automatically by a linter or typechecker, recommend adding that deterministic rule instead of a prose note.
