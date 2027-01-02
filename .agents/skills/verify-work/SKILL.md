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
2. **Exercise the Real Surface:** For web/UI apps, open the running app in a browser (or headless test) to verify layout, interactions, and zero console errors — don't rely on unit tests alone. For browser or web-UI edits (settings, forms, custom skills), full-page reload and re-open the saved item to confirm persistence — never trust an in-place "Saved" toast alone. Never dispatch an automated browser subagent to password-protected local web apps (causes login walls and password-sharing risk) — give the user concise 3-step manual UI click instructions upfront instead.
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
- When optional follow-up work is deferred at closeout, offer to append a compact **"Next Up"** section to the repo's `README.md` with plain-English context and starter prompts (never auto-edit without approval).

## 5. Safe Git Feature-Branch, PR & Local Sync Flow

Never push directly to `main`, and never push, open a PR, or merge until the user has reviewed the diff / Merge Danger card and explicitly approved. Follow `AGENTS.md` Guardrail #10 (`cd <repo-path>` on copy-paste blocks) and Guardrail #11 (`Pending on You` tracking).

- **Retro Before Push/PR (3-Part Retro Proposal Filter):** Before suggesting a GitHub push or PR handoff, run a compact retro (what worked, friction, and exact upfront proposals formatted under the header **`Do you want to codify:`** per `workspace-architect` Mode 3 — never auto-applying). Carry unanswered optional proposals under `Pending on You` (`AGENTS.md` Guardrail #11). **Default to `None`** under `Do you want to codify:` unless a candidate passes **all applicable gates** (never invent filler proposals just to populate the heading):
  - **Gate 1 — Real Bug or Rule of Two:** Only propose fixes for a real security/data/CI bug or friction observed in `>= 2` runs or repositories (auto-drop 1-off guesses, typos, and hypothetical polish).
  - **Gate 2 — Cross-Repo Honesty Tag:** If a proposal targets another repository this chat cannot read, explicitly prefix it with `[Unverified — check target repo first]` instead of claiming a rule or check is missing (N/A for same-repo proposals).
  - **Gate 3 — Mandatory 1-Line Downside ("How This Could Backfire"):** Every proposal shown MUST include one concrete second-order risk or downside right beside it (e.g., adding a forbidden folder to `.gitignore` silently hides mistakes instead of flagging them).
- **Auto-Route Cross-Repo Codifications:** For cross-repo, global-skill/rule, or Rule-of-Two codifications (skipping routine same-repo-only tweaks), automatically propose the exact `../_handoffs/<target-repo>/YYYY-MM-DD-<slug>.md` note (including `Already codified locally:`), plus a compact `CC (Awareness Only — Primary target: <target-repo>)` copy in `../_handoffs/<hub-repo>/` when a private Context Hub is configured and `<target-repo>` is not `<hub-repo>`, and write on approval (see `workspace-architect` Mode 3).
- **Non-Git Local Folder Exception:** Cross-repo isolation forbids editing another **Git repository's** tracked tree, not writing a user-approved note directly to a plain **non-Git** folder (such as `../_handoffs/<repo>/` or an uninitialized container folder like `Projects/business/`) after showing the exact proposed path and content.
- **Visible PR Details in Chat:** Always display the exact **PR Title**, **PR Summary**, and **Merge Danger** card visibly in chat before or alongside any PR handoff so the user can verify everything directly without opening GitHub first.
- **Parallel-Chat Git Hygiene:** Before creating or switching Git branches, run `git status --short`; if unrelated uncommitted changes from another active chat exist, warn the user before switching branches, and if pushing a PR while another chat is still editing, hold off on local `git checkout main` / `git pull` until that chat finishes.
- **Mixed Mirror-Scope Split:** Whenever a PR touches both `.agents/skills/` and `optional-modules/`, include a 1-line split in the handoff (`Mirrored globally: ... | Dormant / not mirrored: ...`) so mirror status is obvious at a glance.
- **Global Skill Mirror-Parity Check:** Whenever a PR updates any universal skill in `.agents/skills/` and the user mirrors skills globally, compare SHA256 hashes (plus `LF` line endings and non-symlink status) across **all** universal skills in `.agents/skills/` against the global harness skill folders listed in `docs/reference/cross-harness-guide.md` — not only the file edited in the current PR — and flag any drifted or missing mirrors to sync after approval.
- **Author-Neutrality & Disk Re-Read:** Treat all prior claims (human, prior AI, or earlier chat summary) as unverified hypotheses until confirmed against fresh commands, disk state, and Git history. Always re-read target config/doc/skill files (including `.agents/skills/verify-work/SKILL.md`) from disk before editing or running a PR handoff in case another session merged changes.
- **One-Time GitHub Repo Hygiene:** Enable **Settings -> General -> Pull Requests -> Automatically delete head branches** on GitHub so merged PR branches do not pile up on the remote.

Whenever verified changes are ready to publish to GitHub:
1. **Verify Live Remote State & Base Cleanly on `origin/main`:** Before creating a new feature branch or preparing a PR handoff, run `git fetch origin --prune` first to verify live `origin/main` and remote branch status (never branch off stale local refs or guess whether an earlier PR is still open). Branch new work from `origin/main` (`git checkout -b <branch> origin/main`); if the working branch sits behind `origin/main` or on top of an already-merged branch, rebase cleanly onto `origin/main` (`git rebase origin/main`, or `git rebase --onto origin/main <old-base>` if detaching from a squashed/merged parent branch) before pushing or opening the PR so the PR is a single clean diff straight into `main`.
2. **Commit on a Clean Feature Branch:** Use a descriptive branch name (`feat/<topic>`, `fix/<topic>`, or `docs/<topic>`), run `git status` first, and stage **only** the specific files changed for this task (avoid blind `git add -A`) so unrelated uncommitted work from another chat is never accidentally swept into the commit. Commit with a Conventional Commit title (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`).
3. **Preferred Automated GitHub CLI (`gh`) Flow (When Installed & Account-Verified):**
   - Check `gh` availability (`gh --version`) and active account (`gh auth status`), and confirm the active GitHub username matches the repository's `origin` remote owner (`git remote get-url origin`) so multi-account users never cross-leak personal, work, or business GitHub accounts.
   - After showing the compact retro, exact **PR Title**, **PR Summary**, and **Merge Danger** card visibly in chat, **explicitly ask** whether the user wants to **commit, push, open PR, merge, delete the branch, and sync/prune local `main` in one approved flow** (instead of stopping halfway after opening the PR).
   - Once the user explicitly approves (e.g., *"looks good, run the full flow"*), either run directly on their behalf (using the harness command-approval prompt as execution confirmation) or provide one self-contained copy-paste block (`AGENTS.md` Guardrail #10) that stops on any error (after Step 2 staging and commit):
     1. `git push -u origin <branch>`
     2. `gh pr create --base main --head <branch> --title "..." --body-file <scratch-file>`
     3. `gh pr merge --merge --delete-branch`
     4. `git checkout main` (only if `gh pr merge --delete-branch` did not already switch to `main`, and only if no parallel chat is actively editing)
     5. `git pull --prune` (only if no parallel chat is actively editing)
   - **Windows PowerShell 5.1 PR-Body Guardrail:** For multiline `gh pr create` or `gh pr edit` descriptions on Windows PowerShell 5.1, always pass `--body-file <scratch-file>` (a temporary UTF-8 `LF` file outside the repo, or deleted before committing) instead of `--body $var` so newlines are never truncated.
   - Follow immediately with a read-only `git status -sb` and `git branch -vv` check confirming the checkout is cleanly back on `main`, synced with `origin/main`, and the local feature branch is deleted (if `gh pr merge --delete-branch` fails during local cleanup, check `gh pr view <num> --json state` before retrying the merge).
4. **Manual Web-UI Fallback (When `gh` Is Missing or Signed Into a Different Account):**
   - Provide the self-contained push block (`git push -u origin <branch>`).
   - Provide a reviewer-ready **PR Title** and **PR Description** (`## Summary`, `## What Changed`, `## Verification`) in **two separate copyable code blocks** so each pastes directly into GitHub before clicking **Create pull request -> Merge pull request -> Delete branch**.
   - Provide the 4-line local sync cleanup block (`cd <repo-path>`, `git checkout main`, `git pull --prune`, `git branch -d <branch>`; pruning clears stale `origin/<branch>` refs right after merging, and never delete an active 0-commit WIP branch that still has uncommitted edits).
5. **Closing Archive & Follow-Up Check:** Confirm whether any finished plan in `docs/active/` should be stamped `ARCHIVED — DO NOT FOLLOW` and moved to `docs/archive/`, and if optional follow-up work is deferred at closeout, offer to append a compact **"Next Up"** section to `README.md` with plain-English context and starter prompts (approval required). After a PR merges and its fulfilled `../_handoffs/<repo>/` handoff note is deleted, check whether a matching `*-cc-*` awareness note exists in the configured hub's `../_handoffs/<hub-repo>/` folder and remind the user to clear it in that hub (respecting cross-repo boundaries). If new work, live tests, or user corrections happened after an earlier pre-PR retro, refresh the compact retro at true chat closeout (`AGENTS.md` Guardrail #9) and verify no unanswered proposals were dropped (`AGENTS.md` Guardrail #11). Once retro is done, the PR is merged, and zero pending items remain, offer: *"All done — want me to archive this chat?"* (never archive silently mid-thread).
