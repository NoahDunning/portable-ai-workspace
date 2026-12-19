---
name: workspace-architect
description: >-
  Use automatically when creating or reorganizing folders/docs, when the user
  says "what's going on here again?", "catch me up", "clean up my messy folder",
  "turn what we just did into a skill", "retro", "test if you're reading my
  rules", or "audit my skills and rules" (6-month anti-hobbling & constraints
  audit).
---

# Workspace Architect (Structure, Level Set, Retro/Skillify & Audits)

Keep the workspace lean, cross-OS portable, human-navigable, and free of stale rules or "hobbling" bloat.

## Mode 1: Level Set (*"What's going on here again?" / "Catch me up"*)

When the user returns to a project or stalled thread, read `AGENTS.md`, `docs/active/`, and recent `git status` / `git log -n 5`, then reply with this exact 4-part card:
1. **Bottom Line:** 1–2 sentences summarizing current state.
2. **Original Purpose:** What we originally set out to build/solve.
3. **Where We Are Now:** What is finished, what is half-done, and any blockers.
4. **Recommended Next Step:** The single cleanest next action (with approval before mutating files).

## Mode 2: Safe Migration & Cleanup (*Existing Messy Workspaces*)

Never delete or overwrite existing user files blindly! Follow this 5-step safety gate:
1. **Read-Only Audit:** Inspect existing folders, configs (`CLAUDE.md`, `GEMINI.md`, `.cursor/`, old rules/skills), and duplicates without changing anything.
2. **Dry-Run Proposal Table:** Output `Current Path | Proposed Action | New Path | Why` plus list what stays untouched.
3. **Explicit Approval:** Stop and wait for the user to approve or tweak the plan.
4. **Non-Destructive `legacy/` Quarantine:** Move displaced/superseded files into gitignored `legacy/` instead of deleting them; deduplicate repeated rules into one canonical home (*one fact, one home*).
5. **Verify:** Run the **Walk Test** below.

## Mode 3: Post-Workflow Retro & Skillify (*"Turn what we just did into a skill" / "Retro"*)

After completing a repeatable multi-step workflow or whenever the user corrects the AI twice on the same issue:
1. Review the session for hidden friction, repeated corrections, or reusable step sequences.
2. **Propose (never auto-apply blindly!)** the highest-leverage improvement using the **Poteto Pyramid**:
   - *First choice:* Can this become a deterministic test, linter rule, or folder boundary?
   - *Second choice:* Should we package this repeatable workflow as a lean new `.agents/skills/<name>/SKILL.md` (with everyday natural-speech triggers in `description:`)?
     - Ask whether the new skill is **project-only** (stays strictly inside this repo's `.agents/skills/`), **universal & shareable** (master copy in the template repo's `.agents/skills/`), or **universal & private** (master copy in the user's private context repo).
     - For **universal** skills, offer to mirror plain `LF` copies (zero Windows symlinks) to the user's local global harness skill folders (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.agents/skills/`) — keep universal global skills lean (~<=10–12) and place tool-specific packs under `optional-modules/`.
   - *Third choice:* A tiny 1-line addition to `docs/reference/` or `AGENTS.md` (only with Standing Rule #1 approval!).
   - **Cross-Repo Handoff Prompt & Generalize Back to Shared Template:** Whenever a proposed **global** (universal & shareable), **personal** (universal & private), or **project-only** skill, preference, or template update belongs in a different repository than the currently open workspace (for example, updating a shared template repo from a private context repo, or updating a personal skill/note in a private context repo from an app repo), do **not** edit across workspace boundaries. Also, whenever fixing repeated workflow friction in an app or private repo, check whether a sanitized, generic version is missing from the shared template repo. In both cases, output a clean, self-contained copy-paste handoff prompt specifying the target repo folder, exact file paths, surgical edits, zero private paths or personal data, and the matching scope/mirroring checklist (mirror global skills across harnesses; keep personal and project-only skills strictly local unless asked).
   - **Multi-Chat Handoff Reconciliation:** When a user pastes handoff updates from multiple chats into one repo, inspect `git status` first to verify whether uncommitted files on disk belong to one of the pasted batches or to genuinely unrelated work to leave unstaged, then offer clean, separate commits on one feature branch.
3. Wait for explicit user approval before writing any new skill or rule.

## Mode 4: Structure Verification (*Walk Test & Markdown Mutation Test*)

- **Walk Test:** Confirm a zero-memory fresh agent pointed only at the repo root can orient itself from `AGENTS.md` (<=120 lines), locate active plans, decisions, `GLOSSARY.md`, and private vs. sample data rules, and correctly skip `docs/archive/`.
- **Markdown Mutation Test:** *"A rule only counts once it has caught a deliberate test."* Temporarily plant a harmless synthetic marker rule in a test copy (or uncommitted scratch test), run a fresh check to verify the AI actually reads and obeys it, then immediately revert the planted rule.

## Mode 5: 6-Month Anti-Hobbling A/B & Constraints Audit

Every ~6 months (or after a major frontier model upgrade):
1. **Constraints Audit:** Scan `AGENTS.md` and `.agents/skills/*/SKILL.md` for overlapping, redundant, contradictory, or low-signal instructions.
2. **A/B Anti-Hobbling Test:** Pick 1–2 representative tasks and compare outputs **With Skill/Rule** vs. **Without Skill/Rule**. If the newer model performs equally well or better without a prescriptive rule, **propose pruning or deleting it** (from both the repo and any mirrored global harness folders) so legacy babysitting never hobbles smarter models.
