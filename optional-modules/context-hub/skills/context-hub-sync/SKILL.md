---
name: context-hub-sync
description: >-
  Project-only skill for a separate Private Context Hub repository. Use
  automatically when the user pastes an end-of-chat summary from ChatGPT,
  Claude, or Gemini, says "sync this to my context hub", "update my context
  from this chat", "harvest my AI memories", or asks to audit or clean up
  external AI platform profiles and instructions.
---

# Context Hub Sync (Classify, Conflict-Check, Safe External Sync & Handoff)

> **Project-Only Scope:** Keep this skill strictly inside `<your-context-hub>/.agents/skills/context-hub-sync/SKILL.md`. Never mirror it into global harness skill folders (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.agents/skills/`).

## Stage 1 — Classify & Route (One Fact, One Home)

1. Read incoming end-of-chat summaries, user notes, or staged exports inside gitignored `inbox/migration/`.
2. Route each durable fact to its **single canonical home** (`global-preferences.md`, `career/`, `personal/`, `project-ideas/`, or `migration/`). Never copy the same fact into two tracked files.
3. **Strict Non-Git Private Vault Boundary:** Immediately exclude PII (SSNs, IDs, street addresses, birthdates), passwords/API keys/tokens, exact financial/tax/account figures, medical records, and legal documents. Tell the user to keep those strictly in their non-Git encrypted or cloud vault — never stage or commit them into Git, even in a private repo.

## Stage 2 — Conflict Check First (Read-Only Before Editing)

1. Read the existing canonical files **before** proposing any edits.
2. Flag every contradiction, outdated preference, or superseded goal in a concise table (`Incoming Claim | Current Canonical File | Proposed Resolution`) and wait for explicit user approval before modifying files.
3. **Root `AGENTS.md` Gate:** Never edit the hub's root `AGENTS.md` without explicit user approval.
4. If `global-preferences.md` changes, offer (after approval) to mirror plain `LF` copies (zero symlinks) to `~/.gemini/GEMINI.md`, `~/.claude/CLAUDE.md`, and `~/.codex/AGENTS.md` and verify matching SHA-256 hashes.

## Stage 3 — Safe External Platform Sync (ChatGPT, Claude, Gemini)

When auditing, pruning, or updating memories, custom instructions, projects, or Gems on external AI platforms:
1. **Ask Before Every Change:** Present a dry-run list and get explicit user approval before every add, edit, or delete.
2. **Archive `BEFORE-*.md` Outside Git First:** Before mutating any external profile, memory list, or instruction block, save a snapshot (`BEFORE-<platform>-<YYYY-MM-DD>.md`) inside gitignored `inbox/migration/` or the user's non-Git vault so nothing is lost on a bad edit.
3. **Verify Web-UI Persistence:** After saving any change in a browser UI, perform a **full-page reload** and re-open the saved item to confirm persistence — never trust an in-place "Saved" toast alone.
4. **Desktop vs. Mobile Folder-Attachment Limits:** Mobile and browser chats typically cannot attach local Git folders directly. Keep trimmed, non-sensitive summary exports ready for cloud-drive links, platform project files, or notebook fallbacks (e.g., Drive / NotebookLM / Claude Projects) whenever mobile access is needed.

## Stage 4 — Verify & PR Handoff

Before finishing any Context Hub update:
1. **Privacy & Hygiene Scan:** Confirm zero secrets, PII, financial/medical/legal figures, unintended personal/work email leaks (`git config user.name` and `git config user.email`), or hardcoded local user-home paths (`C:\Users\...`, `/Users/...`).
2. **Format & Size Gates:** Confirm `LF` line endings on all modified tracked files, clean `git status` with zero files staged from `inbox/migration/` or `private-local/`, and root `AGENTS.md <= 100` lines.
3. **Safe Feature-Branch PR Handoff:** Never push directly to `main`. Stage only this task's specific files on a descriptive feature branch (`docs/<topic>` or `chore/<topic>`), commit cleanly, and hand off:
   - Push block starting with `cd <repo-path>` followed by `git push -u origin <branch>`.
   - **PR Title** and **PR Description** (`## Summary`, `## What Changed`, `## Verification`) in **two separate copyable code blocks**.
   - Local sync cleanup block starting with `cd <repo-path>` (`git checkout main`, `git pull`, `git branch -d <branch>`).
