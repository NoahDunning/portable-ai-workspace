---
name: project-alignment-audit
description: >-
  Use when the user asks "check if everything is aligned", "audit for drift",
  "are all my docs and files in sync?", "alignment check", upfront while
  planning a new skill, module, or cross-doc change, or before major releases
  or refactors (not on tiny 1-line edits). Runs a read-only 4-layer alignment
  audit and waits for approval before fixing anything.
---

# Project Alignment Audit (Read-Only 4-Layer Drift Check)

Catch scope drift, stale docs, broken links, and naming mismatches before they mislead future AI sessions or human readers.

## Hard Rule: Read-Only First

Never edit or delete files during the audit pass. Inspect the repository read-only, present the full Alignment Report Table, and wait for explicit user approval before applying any fixes.

## 4-Layer Inspection Checklist

1. **Layer 1 — Scope & Purpose Alignment:**
   - Read `AGENTS.md` (`Purpose`), `README.md`, and `docs/decisions/`.
   - Check whether folders, skills, modules, and features still fit the project's stated goal and boundaries. Flag anything off-scope or messaging that no longer reflects what the project actually does.
   - In public or shareable template repositories, flag leftover private-chat wording (e.g., internal phase labels like `"Phase 1"`) or owner-specific phrasing that does not belong in a generic public template.
2. **Layer 2 — Docs vs. Reality Drift:**
   - Check counts (number of skills, modules, endpoints, or steps) across `README.md`, `START-HERE.md`, `guide.html`, `docs/`, and ADRs against the actual files on disk.
   - Search for references to deleted, renamed, or moved files/skills.
   - Verify every relative Markdown link (`[text](./path)` or `[text](path)`) points to an existing file.
   - Flag long single-line Mermaid flowchart/diagram node labels (> ~24 characters per line) that clip inside GitHub's fixed-width Mermaid boxes (recommend short 2-line Mermaid Markdown strings without HTML tags).
   - Flag volatile tool/software version numbers duplicated across timeless skills, blueprints, or guides instead of pointing to a designated living version ledger or manifest.
3. **Layer 3 — Naming & Terminology Consistency (`GLOSSARY.md`):**
   - Compare key docs and symbols against `docs/reference/GLOSSARY.md`.
   - Flag banned synonyms, inconsistent feature names, or conflicting labels.
4. **Layer 4 — Repo Hygiene Basics:**
   - **Deterministic Fast Path (Layer 0):** When `optional-modules/repo-hygiene/check_hygiene.py` is present, run it read-only first to verify `AGENTS.md` length, `CLAUDE.md` pointer, `.gitignore` basics, no tracked `_handoffs/`, `LF`/symlinks, relative Markdown links, leaked local paths, skill counts, and `Next Review Due` deterministically before doing manual spot-checks.
   - Confirm root `AGENTS.md` stays <=120 lines (thin router, not a manual).
   - Check `docs/active/` for completed plans that should be stamped `ARCHIVED — DO NOT FOLLOW` and moved to `docs/archive/`.
   - Check for `CRLF` line endings on tracked text files, Windows symlinks, or obvious public-vs-private boundary slips (e.g., personal emails, local user paths, or real data outside `data/private/`).
   - Explicitly scan tracked Markdown and skill files for hardcoded machine paths or local URI links (`file:///`, `C:\Users\`, `C:/Users/`, or `/Users/`) that break on GitHub Web, macOS, and Linux.
   - Flag machine-specific hardware specs, hostnames, or single-machine paths leaking into reusable, machine-agnostic skills or shared docs instead of living in per-machine profile files.
   - Check the `Next Review Due` date inside `.agents/skills/workspace-architect/SKILL.md` against today's date and flag whenever the 6-Month Anti-Hobbling Audit is overdue (or when a major new cloud or local model generation has been adopted).
   - When auditing a shared template repo on a machine with mirrored global harness skill folders (see `docs/reference/cross-harness-guide.md`), compare SHA256 hashes (plus `LF` line endings and non-symlink status) across all universal `.agents/skills/*/SKILL.md` files against those mirrors and report any stale or missing copies in the Alignment Report Table.

## Output Format

Present a concise report with:
1. **Verdict:** `Aligned (0 issues)` or `Drift Found (N issues across X layers)`.
2. **Alignment Report Table:**

| Severity | Layer | File | Mismatch Found | Suggested Fix |
| :--- | :--- | :--- | :--- | :--- |
| High / Med / Low | Scope / Docs / Glossary / Hygiene | Exact path | Concrete discrepancy | Minimal proposed edit |

3. **Approval Prompt:** Ask which fixes the user wants applied (or whether to fix all of them) before making any changes.
