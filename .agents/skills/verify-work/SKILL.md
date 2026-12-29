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
- For apps calling an AI/LLM at runtime (e.g., RAG or chatbot features), include the AI eval scorecard command and threshold gates (see `optional-modules/ai-evals/README.md`).
- Real user flows to exercise (CLI commands, API checks, or browser UI screens) and what proof artifacts (command outputs, screenshots) prove success.

## 2. Proof-Before-Done Execution Checklist

Before reporting completion on any change:
1. **Run Objective Checks:** Execute tests, linters, typecheckers, or deterministic file/schema checks — plus the project's AI eval scorecard (`optional-modules/ai-evals/README.md`) if the app calls an AI/LLM at runtime — and inspect the actual exit code and output.
2. **Exercise the Real Surface:** For web/UI apps, open the running app in a browser (or headless test) to verify layout, interactions, and zero console errors — don't rely on unit tests alone. For browser or web-UI edits (settings, forms, custom skills), full-page reload and re-open the saved item to confirm persistence — never trust an in-place "Saved" toast alone.
3. **Check Cross-OS & Git Hygiene:** Confirm clean `git status`, `LF` line endings, zero staged files from `.env`, `data/private/`, or `personal/`, and that `git config user.name` and `git config user.email` match the repository's intended account before committing (preventing personal/work email leaks in commit history).

### Local-to-Cloud Final Gate Handoff
When a local model finishes the final slice on a feature branch:
1. Automatically verify `git status` shows zero `.env`, `data/private/*`, or `personal/*` files (and ensure the diff is PII-sanitized).
2. Print a ready-to-paste **Cloud Review Prompt** instructing a fresh Cloud session to run `.agents/skills/deslop-and-review/SKILL.md` and `.agents/skills/security-audit/SKILL.md` on the feature-branch diff against `main` (`git diff main...HEAD`) before opening a PR.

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

Never push directly to `main`, and never push, open a PR, or merge until the user has reviewed the diff / Merge Danger card and explicitly approved. Always start every copy-paste terminal handoff block with `cd <repo-path>` so commands run in the right folder regardless of where the user's terminal is open.

- **Retro Before Push/PR:** Before suggesting a GitHub push or PR handoff, run a compact retro (what worked, friction, optional rule/skill proposals written out with exact proposed text upfront — never auto-applying). Carry any unanswered optional proposals under `Pending on You` (**Optional** first, then **Required (Next)** at the bottom of the checklist) until explicitly accepted, parked, or skipped.
- **Visible PR Details in Chat:** Always display the exact **PR Title**, **PR Summary**, and **Merge Danger** card visibly in chat before or alongside any PR handoff so the user can verify everything directly without opening GitHub first.
- **Parallel-Chat Git Hygiene:** Before creating or switching Git branches, run `git status --short`; if unrelated uncommitted changes from another active chat exist, warn the user before switching branches, and if pushing a PR while another chat is still editing, hold off on local `git checkout main` / `git pull` until that chat finishes.
- **Mixed Mirror-Scope Split:** Whenever a PR touches both `.agents/skills/` and `optional-modules/`, include a 1-line split in the handoff (`Mirrored globally: ... | Dormant / not mirrored: ...`) so mirror status is obvious at a glance.
- **Global Skill Mirror-Parity Check:** Whenever a PR updates any universal skill in `.agents/skills/` and the user mirrors skills globally, compare SHA256 hashes (plus `LF` line endings and non-symlink status) across **all** universal skills in `.agents/skills/` against whichever local global harness folders exist (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.agents/skills/`) — not only the file edited in the current PR — and flag any drifted or missing mirrors to sync after approval.
- **Re-Read Current Skills in Resumed Chats:** Before running a PR handoff in a long or resumed chat, re-read `.agents/skills/verify-work/SKILL.md` from disk instead of relying on an earlier in-chat copy that newer commits on `main` may have superseded.
- **One-Time GitHub Repo Hygiene:** Enable **Settings -> General -> Pull Requests -> Automatically delete head branches** on GitHub so merged PR branches do not pile up on the remote.

Whenever verified changes are ready to publish to GitHub:
1. **Verify Live Remote State & Base Cleanly on `origin/main`:** Before creating a new feature branch or preparing a PR handoff, run `git fetch origin --prune` first to verify live `origin/main` and remote branch status (never branch off stale local refs or guess whether an earlier PR is still open). Branch new work from `origin/main` (`git checkout -b <branch> origin/main`); if the working branch sits behind `origin/main` or on top of an already-merged branch, rebase cleanly onto `origin/main` (`git rebase origin/main`, or `git rebase --onto origin/main <old-base>` if detaching from a squashed/merged parent branch) before pushing or opening the PR so the PR is a single clean diff straight into `main`.
2. **Commit on a Clean Feature Branch:** Use a descriptive branch name (`feat/<topic>`, `fix/<topic>`, or `docs/<topic>`), run `git status` first, and stage **only** the specific files changed for this task (avoid blind `git add -A`) so unrelated uncommitted work from another chat is never accidentally swept into the commit. Commit with a Conventional Commit title (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`).
3. **Preferred Automated GitHub CLI (`gh`) Flow (When Installed & Account-Verified):**
   - Check `gh` availability (`gh --version`) and active account (`gh auth status`), and confirm the active GitHub username matches the repository's `origin` remote owner (`git remote get-url origin`) so multi-account users never cross-leak personal, work, or business GitHub accounts.
   - After showing the compact retro, exact **PR Title**, **PR Summary**, and **Merge Danger** card visibly in chat, **explicitly ask** whether the user wants to **commit, push, open PR, merge, delete the branch, and sync/prune local `main` in one approved flow** (instead of stopping halfway after opening the PR).
   - Once the user explicitly approves (e.g., *"looks good, run the full flow"*), either run directly on their behalf (using the harness command-approval prompt as execution confirmation) or provide one copy-paste block starting with `cd <repo-path>` that stops on any error (after Step 2 staging and commit):
     1. `git push -u origin <branch>`
     2. `gh pr create --base main --head <branch> --title "..." --body "..."`
     3. `gh pr merge --merge --delete-branch`
     4. `git checkout main` (only if `gh pr merge --delete-branch` did not already switch to `main`, and only if no parallel chat is actively editing)
     5. `git pull --prune` (only if no parallel chat is actively editing)
   - Follow immediately with a read-only `git status -sb` and `git branch -vv` check confirming the checkout is cleanly back on `main`, synced with `origin/main`, and the local feature branch is deleted (if `gh pr merge --delete-branch` fails during local cleanup, check `gh pr view <num> --json state` before retrying the merge).
4. **Manual Web-UI Fallback (When `gh` Is Missing or Signed Into a Different Account):**
   - Provide the push block starting with `cd <repo-path>` followed by `git push -u origin <branch>`.
   - Provide a reviewer-ready **PR Title** and **PR Description** (`## Summary`, `## What Changed`, `## Verification`) in **two separate copyable code blocks** so each pastes directly into GitHub before clicking **Create pull request -> Merge pull request -> Delete branch**.
   - Provide the 4-line local sync cleanup block starting with `cd <repo-path>`: `cd <repo-path>`, `git checkout main`, `git pull --prune`, `git branch -d <branch>` (pruning clears stale `origin/<branch>` refs right after merging; if auditing stale branches with `git branch --merged main`, never delete an active 0-commit WIP branch that still has uncommitted edits).
5. **Closing Archive & Follow-Up Check:** Confirm whether any finished plan in `docs/active/` should be stamped `ARCHIVED — DO NOT FOLLOW` and moved to `docs/archive/`. If new work, live tests, or user corrections happened after an earlier pre-PR retro, refresh the compact retro at true chat closeout (matching `AGENTS.md` Guardrail #9), and verify no unanswered retro/skill proposals remain dropped (keep unanswered optional items under `Pending on You` -> **Optional** until accepted, parked, or skipped).
