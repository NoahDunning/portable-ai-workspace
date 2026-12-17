---
name: verify-work
description: >-
  Use automatically before claiming any feature or fix is complete, before
  merging or pushing a PR, when setting up a new software project, or when the
  user says "prove it works", "verify this", "is this safe to merge?", "push
  this to GitHub", "open a PR", or "check everything". Enforces
  proof-before-done, Merge Danger summaries, safe feature-branch PR handoffs,
  and finished-plan archiving prompts.
---

# Verify Work (Proof-Before-Done, Merge Danger & Auto-Archive Prompt)

Never claim *"Done!"* or *"Tests pass!"* without concrete, freshly executed evidence.

## 1. Per-Project Verification Runbook (New Projects)

If this repository is a newly spawned software app and `docs/reference/verification.md` does not exist yet, generate it once defining:
- How to boot/build the app cleanly on Windows, macOS, and Linux (using `data/sample/`).
- Exact automated test, lint, and typecheck commands.
- Real user flows to exercise (CLI commands, API checks, or browser UI screens) and what proof artifacts (command outputs, screenshots) prove success.

## 2. Proof-Before-Done Execution Checklist

Before reporting completion on any change:
1. **Run Objective Checks:** Execute tests, linters, typecheckers, or deterministic file/schema checks and inspect the actual exit code and output.
2. **Exercise the Real Surface:** For web/UI apps, open the running app in a browser (or headless test) to verify layout, interactions, and zero console errors — don't rely on unit tests alone.
3. **Check Cross-OS & Git Hygiene:** Confirm clean `git status`, `LF` line endings, and zero staged files from `.env`, `data/private/`, or `personal/`.

## 3. Merge Danger Card (Before Committing / Merging Non-Trivial Changes)

Present a compact 3-part card so the user can approve with confidence:
- **`## Summary`:** Smallest clear explanation (or tiny diagram) of what changed and why.
- **`## Evidence`:** Concrete before/after behavior plus exact verification commands/screenshots run and their results.
- **`## Merge Danger`:**
  - **Door Type:** *Two-way door* (easy to revert) vs. *One-way door* (data migration, public API/URL break, secret rotation).
  - **Blast Radius:** Which modules, users, or data files could be impacted if something goes wrong.

## 4. Automatic End-of-Feature Archive & Retro Prompt

After verification succeeds, inspect `docs/active/`:
- If any plan in `docs/active/` is now completed or superseded, **prompt the user**: *"Looks like `docs/active/<file>.md` is finished — want me to stamp it `ARCHIVED — DO NOT FOLLOW` and move it to `docs/archive/`?"* (Never move files silently without approval.)
- If the session involved a repeatable workflow or repeated correction, briefly offer to run `.agents/skills/workspace-architect/SKILL.md` Mode 3 (**Retro / Skillify**).

## 5. Safe Git Feature-Branch, PR & Local Sync Flow

Never push directly to `main`. Whenever verified changes are ready to publish to GitHub:
1. **Commit on a Clean Feature Branch:** Create a descriptive branch (`feat/<topic>`, `fix/<topic>`, or `docs/<topic>`) and commit with a Conventional Commit title (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`).
2. **Provide a Ready-to-Paste PR Handoff:** Give the user:
   - The exact push command (`git push -u origin <branch>`).
   - A clean, recruiter-ready **PR Title & Markdown Description** (`## Summary`, `## What Changed`, `## Verification`) ready to copy into GitHub before clicking **Create pull request -> Merge pull request -> Delete branch**.
3. **Provide the 3-Line Local Sync Cleanup:** Remind the user to sync their local checkout back to `main` afterwards:
   - `git checkout main`
   - `git pull`
   - `git branch -d <branch>`
