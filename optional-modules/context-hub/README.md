# Optional Module: Private Context Hub (`context-hub/`)

> **Dormant by Default:** Plug this module **only** into a separate **private** personal/career Context Hub repository — never into a public software app repository. Leave it untouched for standard software projects built from `portable-ai-workspace`.

## 1. The Private Context Hub Pattern (2-Repo Split)

`portable-ai-workspace` keeps **one project per repository** so software repos stay lean and safe to share. A **Private Context Hub** is a separate, private Git repository where you store durable personal AI preferences, career summaries, project briefs, and cross-platform sync notes so they travel cleanly across harnesses without cluttering any app repo.

### Hard Safety Boundaries
1. **Never store application source code inside your Context Hub:** Draft and refine rough briefs inside `project-ideas/`, then spawn a fresh repo from `portable-ai-workspace` and paste the brief into a new chat as message #1.
2. **Keep high-sensitivity data strictly outside Git (even private repos):** Never commit PII (SSNs, government IDs, street addresses, birthdates), passwords/API keys/tokens, exact financial/tax/account figures, medical records, or legal documents. Store those strictly in a non-Git encrypted folder, password manager, or private cloud vault.
3. **Never place a live `.git/` folder inside OneDrive, Google Drive, or Dropbox:** Keep live Git repos in a normal local folder (e.g., `~/Projects/<your-context-hub>/`) backed up via a private GitHub repo (see [Cross-Harness Guide](../../docs/reference/cross-harness-guide.md)).

---

## 2. Minimal Starter Folder Map & `.gitignore`

```text
<your-context-hub>/
|-- AGENTS.md                    # Private-hub router (keep <= 100 lines)
|-- CLAUDE.md                    # 1-line pointer: @AGENTS.md
|-- .gitignore                   # Blocks raw exports, snapshots, and secrets
|-- .agents/
|   `-- skills/
|       `-- context-hub-sync/
|           `-- SKILL.md         # Copied from this module (project-only)
|-- global-preferences.md        # Canonical personal AI rules (mirrored to harnesses)
|-- career/                      # Non-sensitive role targets, resume bullets, prep
|-- personal/                    # Non-sensitive workflows, preferences, checklists
|-- project-ideas/               # Rough briefs before spawning app repos
|-- migration/                   # Tracked sync checklists & status (no raw dumps)
|-- private-local/               # GITIGNORED (optional): local-only vault links
`-- inbox/
    |-- migration/               # GITIGNORED: raw exports & BEFORE-*.md snapshots
    `-- retro-sweeps/            # GITIGNORED: Mode 5 cross-chat batch digests & reports
```

### Copy-Paste Starter `.gitignore`
```gitignore
# Secrets & local-only vault links
.env
.env.*
private-local/

# Raw platform exports, pre-edit safety snapshots & Mode 5 cross-chat digests
inbox/migration/
inbox/retro-sweeps/
BEFORE-*.md
```

Verify your ignore rules right after creating the repo:
```text
git check-ignore -v inbox/migration/test.md inbox/retro-sweeps/test.md private-local/test.md .env
```

---

## 3. Multi-Platform Context Harvest Playbook

Use this playbook once to consolidate scattered memories across external web-chat platforms, or periodically when refreshing your profiles.

> **Before You Start — Use Max Model & Highest Reasoning Effort:** Switch **ChatGPT**, **Claude**, and **Gemini** to their **strongest available model and highest reasoning/thinking effort** before running the export prompts below (and during your local deduplication pass). Fast or lightweight modes often drop nuance, skip older memories, or produce shallow summaries.

### Step 1 — Run 1-Message Export Prompts (Save Outputs to Gitignored `inbox/migration/`)

**ChatGPT** *(save output as `inbox/migration/chatgpt-export.md`)*
```text
List everything you currently retain about me across Saved Memories, Custom Instructions, and recurring preferences or active projects. Output clean Markdown grouped under: (1) Preferences & Communication Style, (2) Career & Skills, (3) Active Projects & Goals, (4) Recurring Workflows, and (5) Uncertainties or Possibly Outdated Items. Exclude passwords, API keys, account numbers, street addresses, and sensitive financial, medical, or legal figures.
```

**Claude** *(save output as `inbox/migration/claude-export.md`)*
```text
Export a structured Markdown summary of all profile facts, memory entries, style preferences, project instructions, and recurring goals you have for me. Group under: (1) Preferences & Voice, (2) Career & Background, (3) Active Projects & Ideas, (4) Recurring Workflows, and (5) Potential Conflicts or Stale Assumptions. Omit credentials, PII, and exact financial, medical, or legal records.
```

**Gemini** *(save output as `inbox/migration/gemini-export.md`)*
```text
Summarize all Saved Info, Gem instructions, communication preferences, and recurring goals/workflows you have stored for me in structured Markdown grouped under: (1) Preferences & Style, (2) Career & Learning, (3) Active Projects & Ideas, (4) Saved Workflows, and (5) Items That May Be Outdated. Exclude passwords, API keys, PII, and sensitive financial, medical, or legal details.
```

### Step 2 — Local Audit & Deduplication
1. Open `<your-context-hub>/` in your local coding agent harness (Antigravity, Claude Code, Codex, or Cursor).
2. Ask the agent to run `.agents/skills/context-hub-sync/SKILL.md` on the raw files in `inbox/migration/`.
3. Review the conflict table before approving edits so every durable fact lands in one canonical home and any sensitive details stay outside Git.

### Step 3 — Refresh Clean External Profiles (Optional)
Once your local canonical files are clean, ask `context-hub-sync` to prepare trimmed, consistent profile summaries for ChatGPT, Claude, and Gemini (following Stage 3: archive `BEFORE-*.md` outside Git first, approve every change, and full-page reload to verify persistence).

---

## 4. How to Plug In & Unplug Cleanly

- **Plug In (Strictly Inside Your Private Context Hub):**
  1. Create a **private** Git repository and clone it into a normal local folder (outside OneDrive/Dropbox).
  2. Set up the starter folders and `.gitignore` above.
  3. Copy [skills/context-hub-sync/SKILL.md](./skills/context-hub-sync/SKILL.md) strictly into `<your-context-hub>/.agents/skills/context-hub-sync/SKILL.md`.
  4. **Do not mirror `context-hub-sync` into global harness skill folders** (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.agents/skills/`) — keep it scoped strictly to your private Context Hub so your global skill roster stays lean.
- **Clean Unplug:** Delete `.agents/skills/context-hub-sync/` from your private hub (or ignore this folder in app repos). Zero impact on core `portable-ai-workspace` projects.
