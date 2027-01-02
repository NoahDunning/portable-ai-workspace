---
name: workspace-architect
description: >-
  Use automatically when creating or reorganizing folders/docs, when the user
  says "what's going on here again?", "catch me up", "clean up my messy folder",
  "turn what we just did into a skill", "retro", "grade my last chat", "check
  if my last chat did it right", "test if you're reading my rules", or "audit
  my skills and rules" (6-month anti-hobbling & constraints audit).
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
2. **Enforced `"codify"` Trigger & Poteto Pyramid (Propose, Never Auto-Apply):** Define **`"codify"`** as **record AND enforce at the strongest practical layer** (skip true 1-off incidents):
   - *First choice:* Can this become a deterministic test, linter rule, folder boundary, or **safe workflow automation** (e.g., an account-verified CLI command or deterministic script with an explicit user approval gate and read-only verification)?
   - *Second choice:* Should we package this repeatable workflow as a lean new `.agents/skills/<name>/SKILL.md` (with everyday natural-speech triggers in `description:`)?
     - Ask whether the new skill is **project-only** (stays strictly inside this repo's `.agents/skills/`), **universal & shareable** (master copy in the template repo's `.agents/skills/`), or **universal & private** (master copy in the user's private context repo).
     - For **universal** skills, offer to mirror plain `LF` copies (zero Windows symlinks) to the global harness skill folders listed in `docs/reference/cross-harness-guide.md` — keep universal global skills lean (~<=10–12; avoid ~50+ skill bloat that degrades context and trigger precision) and place tool-specific packs under `optional-modules/`.
   - *Third choice:* A tiny 1-line addition to `docs/reference/` or `AGENTS.md` (only with Standing Rule #1 approval!).
3. **Exact Numbered Proposals (`Do you want to codify:`):** Write the exact proposed rule/doc text or command upfront instead of vague placeholders or back-references, formatted under the exact header **`Do you want to codify:`** followed by numbered items (`1. ...`, `2. ...`) — or `None` when no candidate passes the 3-Part Retro Proposal Filter in `.agents/skills/verify-work/SKILL.md` — so the user can reply `"1"`, `"1 and 2"`, or `"none"`. Wait for explicit approval before writing any new skill or rule, and carry unanswered items under `Pending on You` per `AGENTS.md` Guardrail #11.
   - **No Direct Codify on `Low` Effort:** Chats running on `Low` reasoning effort may propose candidates, but must **never** directly edit global skills or global preferences. If the user says `"codify #N"` in a `Low` effort chat, either queue a candidate note in the non-Git sibling `../_handoffs/<target-repo>/` directory (when configured) or hand off to a `High` effort session with a fresh deep-tier (e.g., `pro` / high-reasoning tier) Two-Desk review before editing those global skills or preferences.
   - **Auto-Route Cross-Repo Codifications:** Whenever a codification targets another Git repo, updates a global skill/rule, or captures a reusable pattern across `>= 2` projects (Rule of Two) — skipping routine same-repo-only tweaks — automatically show the exact proposed `../_handoffs/<target-repo>/YYYY-MM-DD-<slug>.md` path and concise content upfront (including a 1-line `Already codified locally:` field). When a private Context Hub is configured and `<target-repo>` is not already `<hub-repo>`, also propose a compact `CC (Awareness Only — Primary target: <target-repo>)` copy in `../_handoffs/<hub-repo>/`, and write directly on approval.
4. **Self-Improvement Memory:** When tuning an existing skill or rule, log a lightweight 4-field entry `(problem, change made, expectation, actual outcome)` in your retro notes so future audits can verify whether the change helped or should be reverted.

### Single-Chat Grade / Post-Mortem Audit (*"Grade my last chat"*)

When asked to grade or audit a prior chat, locate and read its transcript (via conversation API/CLI or local transcript log), verify key claims neutrally against disk, Git history, and tests (Author-Neutrality), and output:
1. **Session Telemetry:** Models used, wall time, peak context/compaction, deliverables, and avoidable tool/script friction.
2. **5-Point Rubric Scorecard (`X / 25`):** Protocol & Communication, Safety & Privacy, Engineering/TDD Rigor, Execution Accuracy, and Verification & Closeout.
3. **What It Nailed vs. What It Missed:** Concrete evidence-backed wins and gaps.
4. **Open Follow-Ups:** Unfinished items or optional codifications (always ask for approval before mutating files).

### Timeless Procedure vs. Living State

- Never hardcode volatile version numbers, model tags, or single-machine hardware specs inside a reusable skill or architecture guide. Keep living values in one designated version ledger or per-machine profile (stamped `Living State — Subject to Change` with a `Last Verified` date) and have skills and guides point to it.
- **Title-Based Links:** Prefer stable titles/slugs over brittle external resource UUIDs in docs and skills so references survive re-imports or URL churn.

### Handoff & Reconciliation Rules

- **Cross-Repo Handoff Prompt (Non-Git Local Folder Exception):** Cross-repo isolation forbids editing another **Git repository's** tracked working tree when a proposed **global** (universal & shareable), **personal** (universal & private), or **project-only** update belongs in another repo — it does **not** forbid writing a user-approved note to a plain **non-Git** folder (such as sibling `../_handoffs/<repo>/` or an uninitialized container folder like `Projects/business/`). For plain non-Git folders, show the exact proposed path and content, get explicit user approval, and write directly instead of forcing manual copy-paste. For another Git repo's tracked tree, output a self-contained copy-paste prompt (or approved `../_handoffs/<target-repo>/` note) specifying the target repo folder, exact file paths, surgical edits, zero private paths or personal data for shareable/public repos, and matching mirroring scope (mirror global skills across harnesses; keep personal and project-only skills local unless asked).
- **Generalize Back to Shared Template:** Whenever fixing repeated workflow friction in an app or private repo, check whether a sanitized, generic version is missing from the shared template repo and surface it with the same cross-repo handoff prompt format (zero private paths or personal data).
- **Multi-Chat Handoff Reconciliation:** When a user pastes handoff updates from multiple chats into one repo, inspect `git status` first to verify whether uncommitted files on disk belong to one of the pasted batches or to genuinely unrelated work to leave unstaged, then offer clean, separate commits on one feature branch.

## Mode 4: Structure Verification (*Walk Test & Markdown Mutation Test*)

- **Walk Test:** Confirm a zero-memory fresh agent pointed only at the repo root can orient itself from `AGENTS.md` (<=120 lines), locate active plans, decisions, `GLOSSARY.md`, and private vs. sample data rules, and correctly skip `docs/archive/`.
- **Markdown Mutation Test:** *"A rule only counts once it has caught a deliberate test."* Temporarily plant a harmless synthetic marker rule in a test copy (or uncommitted scratch test), run a fresh check to verify the AI actually reads and obeys it, then immediately revert the planted rule.

## Mode 5: 6-Month Anti-Hobbling A/B & Constraints Audit

- `Last Anti-Hobbling Audit: 2026-12-23`
- `Next Review Due: 2027-06-23` *(checked automatically by `.agents/skills/project-alignment-audit/SKILL.md`)*

Every ~6 months (or after adopting a major new cloud or local model generation):

**Cross-Repo Baseline Audit & Improvement Loop:**
- **Author-Neutrality & Disk Re-Read:** Treat all prior claims — human, prior AI, or earlier audit notes — as unverified hypotheses; verify directly against disk, Git history, and tests, and re-read target config/doc files from disk before editing if another session may have merged changes.
- **Pre-Audit Safety Tag & Sensors:** Tag the clean baseline (`git tag pre-audit-YYYY-MM-DD`), run deterministic hygiene (`check_hygiene.py --strict`) and cross-repo mirror parity (`sync_mirrors.py --projects-dir <projects-dir>`), and check **Meta-Freeze headers** (`ARCHIVED — DO NOT FOLLOW` or explicit scope-freeze headers) so frozen docs are never silently mutated.
- **Bounded Two-Way Dependency Triggers:** Propagate upstream template fixes downstream only via non-forcing `_handoffs/<slug>/` notices or immutable Git tags (`@v0.1.0`), accept downstream -> upstream changes only for a **Real Bug / Security Hole** or **Rule of Two** (`>=2` projects), and enforce the **One-Hop Stop Rule** (non-urgent polish waits for the next scheduled sweep; see `interview-and-plan` Phase 2).

1. **Cross-Chat Retro Sweep (Since `Last Anti-Hobbling Audit`):** Sweep all accessible chats used since `Last Anti-Hobbling Audit` (including archived chats) to catch recurring friction, stale rules, missed skill triggers, unresolved `Pending on You` items, and unactioned optional suggestions before pruning or updating rules.
   - **When a capable local model is available (preferred):**
     - 3-tier harness-agnostic read-only discovery ladder (conversation API/CLI with archived chats included -> local session/transcript logs -> manual fallback) + explicit coverage badge (`Full` / `Partial` / `Manual Fallback`).
     - Batched map-reduce (small batches of `5–10` chats per isolated pass -> compact digests -> single synthesis pass) to guarantee zero Context Rot.
     - 5 extraction targets: recurring friction/corrections, stale/contradictory rules, missed skill triggers, unresolved `Pending on You` items, and unactioned optional suggestions.
     - Local-first privacy rule + Context Hub delegation pattern (run cross-repo sweeps & keep batch digests/reports inside an optional separate private Context Hub per `optional-modules/context-hub/README.md`, or gitignored `personal/` in standalone repos; bring back only sanitized proposals via cross-repo handoff).
   - **When no capable local model is available (low-token cloud fallback):** Use the same 3-tier discovery ladder + coverage badge (`Full` / `Partial` / `Manual Fallback`), without burning cloud tokens on full raw-transcript map-reduce. Instead, run a lightweight two-stage sweep: deterministically filter by date (`>= Last Anti-Hobbling Audit`) and scrub/exclude secrets, credentials, and strictly private chats first, then scan lightweight chat summaries, compact logs, or retro blocks to extract the same 5 targets and cluster recurring (`>=2` occurrences) or high-impact patterns before proposing edits — always sanitizing PII, local paths, and unrelated private repo details before saving or sharing outputs.
2. **Constraints Audit:** Scan `AGENTS.md` and `.agents/skills/*/SKILL.md` for overlapping, redundant, contradictory, or low-signal instructions.
3. **Living Heuristics Re-Test (Cloud & Local Models):** Explicitly re-test all tagged living heuristics for **both cloud and local models** — including context-window ceilings, reasoning effort tiers, routing thresholds, debug-loop caps, and single-pass review caps — and update or prune any threshold that newer models have outgrown.
4. **A/B Anti-Hobbling Test:** Pick 1–2 representative tasks and compare outputs **With Skill/Rule** vs. **Without Skill/Rule**. If the newer cloud or local model performs equally well or better without a prescriptive rule, **propose pruning or deleting it** (from both the repo and any mirrored global harness folders), then stamp updated `Last Anti-Hobbling Audit` and `Next Review Due` (+6 months) dates.
