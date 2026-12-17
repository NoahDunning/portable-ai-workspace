---
name: project-alignment-audit
description: >-
  Use when the user asks "check if everything is aligned", "audit for drift",
  "are all my docs and files in sync?", "alignment check", or before major
  releases or refactors (not on tiny 1-line edits). Runs a read-only 4-layer
  alignment audit and waits for approval before fixing anything.
---

# Project Alignment Audit (Read-Only 4-Layer Drift Check)

Catch scope drift, stale docs, broken links, and naming mismatches before they mislead future AI sessions or human readers.

## Hard Rule: Read-Only First

Never edit or delete files during the audit pass. Inspect the repository read-only, present the full Alignment Report Table, and wait for explicit user approval before applying any fixes.

## 4-Layer Inspection Checklist

1. **Layer 1 — Scope & Purpose Alignment:**
   - Read `AGENTS.md` (`Purpose`), `README.md`, and `docs/decisions/`.
   - Check whether folders, skills, modules, and features still fit the project's stated goal and boundaries. Flag anything off-scope or messaging that no longer reflects what the project actually does.
2. **Layer 2 — Docs vs. Reality Drift:**
   - Check counts (number of skills, modules, endpoints, or steps) across `README.md`, `START-HERE.md`, `guide.html`, `docs/`, and ADRs against the actual files on disk.
   - Search for references to deleted, renamed, or moved files/skills.
   - Verify every relative Markdown link (`[text](./path)` or `[text](path)`) points to an existing file.
3. **Layer 3 — Naming & Terminology Consistency (`GLOSSARY.md`):**
   - Compare key docs and symbols against `docs/reference/GLOSSARY.md`.
   - Flag banned synonyms, inconsistent feature names, or conflicting labels.
4. **Layer 4 — Repo Hygiene Basics:**
   - Confirm root `AGENTS.md` stays <=120 lines (thin router, not a manual).
   - Check `docs/active/` for completed plans that should be stamped `ARCHIVED — DO NOT FOLLOW` and moved to `docs/archive/`.
   - Check for `CRLF` line endings on tracked text files, Windows symlinks, or obvious public-vs-private boundary slips (e.g., personal emails, local user paths, or real data outside `data/private/`).

## Output Format

Present a concise report with:
1. **Verdict:** `Aligned (0 issues)` or `Drift Found (N issues across X layers)`.
2. **Alignment Report Table:**

| Severity | Layer | File | Mismatch Found | Suggested Fix |
| :--- | :--- | :--- | :--- | :--- |
| High / Med / Low | Scope / Docs / Glossary / Hygiene | Exact path | Concrete discrepancy | Minimal proposed edit |

3. **Approval Prompt:** Ask which fixes the user wants applied (or whether to fix all of them) before making any changes.
