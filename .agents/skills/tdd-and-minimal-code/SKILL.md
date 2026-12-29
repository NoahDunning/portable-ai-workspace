---
name: tdd-and-minimal-code
description: >-
  Use automatically whenever writing new application code, implementing a
  feature, fixing a bug, or refactoring logic (e.g., "build this feature",
  "implement this", "fix this bug"). Enforces YAGNI minimalism, vertical-slice
  test-first development, and root-cause debugging.
---

# TDD & Minimal Code (YAGNI + Test-First + Root-Cause Debugging)

Build clean, boring, verifiable software — never bloated AI boilerplate.

## 1. The YAGNI Minimalism Ladder (Check Before Writing Code)

Before creating new files, helper wrappers, or installing packages, walk this checklist:
1. **Do we actually need this right now?** Skip speculative abstractions, unused config flags, and "just in case" factory classes.
2. **Does the platform or standard library already do this?** Prefer native HTML/CSS/JS, standard library functions, or existing repo utilities over adding a new dependency.
3. **Is there one obvious home for this logic?** Follow existing directory boundaries and canonical names in `docs/reference/GLOSSARY.md`.
4. **Keep security and validation intact:** Minimal code NEVER means skipping input validation, error boundaries at untrusted edges, or tests.

## 2. Vertical-Slice Test-Driven Development (Red -> Green -> Refactor)

For each small, independent vertical slice of behavior (sized cleanly inside a single focused session):
1. **Red:** Write the smallest failing automated test at the cleanest public seam (testing *behavior*, not private implementation details). Run it and confirm it fails for the expected reason.
   - **Planted-Bug Proof *(living heuristic for both cloud and local models — subject to Mode 5 Anti-Hobbling review)*:** Verify every new critical invariant/test fails at least once before passing (against the unimplemented path or a temporary planted bug) so tests cannot pass vacuously or mock away real databases/boundaries.
2. **Green:** Write the simplest, most direct code that makes the test pass.
3. **Verify:** Run the full relevant test suite + linter/typechecker (if configured for this project) to ensure zero regressions.
4. **Defer deep style polish to Desk 2:** Avoid chasing huge style checklists mid-build; once behavior passes cleanly, run `.agents/skills/deslop-and-review/SKILL.md` in a fresh pass.
5. **Local-Context Slice Boundary Rule *(living heuristic for local models — subject to Mode 5 Anti-Hobbling review)*:** When running inside a smaller-context local harness (e.g., `<=32K` token window), scope each slice as a focused `<=3`-file inline micro-task (with any needed schema pasted directly), complete and verify **1 vertical slice**, update/reference progress in `docs/active/<plan>.md`, and explicitly pause to tell the user to start a fresh session for the next slice (preventing auto-compaction from silently erasing earlier plan decisions; if a repeat-action or compaction loop still occurs, stop and escalate per `.agents/skills/model-and-escalation-router/SKILL.md`).
6. **Cross-OS Persisted-Path Runtime Invariant:** Never persist raw OS-absolute or backslash paths (e.g., `str(Path(...))`) inside SQLite, JSON, or config state. Route all persisted paths through a POSIX forward-slash relative-path helper and add a unit test asserting persisted values fail `is_absolute()` and contain zero `\`.

## 3. Systematic Root-Cause Debugging (When Fixing Bugs)

Never apply blind trial-and-error patches or suppress errors with empty `try/catch` blocks:
1. **Reproduce:** Capture the exact failing input, error message, or test case first.
2. **Isolate Root Cause:** Trace the actual data flow/state transition until you can explain *why* the bug happens in 1–2 plain sentences.
3. **Regression Test First:** Write a failing test proving the bug exists.
4. **Fix & Verify:** Fix the root cause cleanly and prove the regression test (plus existing tests) now pass.
5. **Escalate to Deterministic Check:** If this bug class could happen again, note whether a linter rule or type constraint should ban it permanently.
6. **Exit Handover on 2x Debug Loops *(living heuristic for both cloud and local models — subject to Mode 5 Anti-Hobbling review)*:** If debugging stalls twice on the same failure without narrowing the root cause, stop burning context — write a compact handover note (changes tried, dead ends ruled out, exact failing command/error) and move to a fresh thread (or escalate via `.agents/skills/model-and-escalation-router/SKILL.md`).
