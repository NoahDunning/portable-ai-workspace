---
name: model-and-escalation-router
description: >-
  Use automatically when deciding between a deterministic script, a local AI
  model, or a cloud frontier model, choosing a reasoning effort level, handling
  sensitive/private files or local OCR, escalating when a local model stalls,
  or proactively appending a 1-line Model/Effort Tip at task start or phase
  transitions, or configuring a pluggable local/cloud runtime AI adapter (BYOK)
  (e.g., "which model should I use?", "should this run locally?", "what effort
  level?", "escalate to cloud").
---

# Model, Harness & Escalation Router

Choose the cheapest, safest, and most reliable execution layer — without hardcoding volatile model versions, hardware specs, or machine names.

> **Living Heuristics Notice:** All model-behavior heuristics below (routing thresholds, context-window assumptions, effort tiers, and loop caps) apply to **both cloud and local models** and are **living heuristics subject to re-testing and pruning during Mode 5 (6-Month Anti-Hobbling Audit)** in `.agents/skills/workspace-architect/SKILL.md` as models improve.

## Machine-Agnostic Rule (Read Active Profile First)

Never hardcode specific model tags, VRAM numbers, or single-machine specs in shared skills or docs. If the workspace contains per-machine profiles (for example, `personal/machines/*.md` or local machine docs stamped `Living State — Subject to Change`), read the active machine profile to resolve concrete local model slots, hardware limits, and model-specific caveats.

## 3-Layer Decision Ladder *(Living Heuristic — Cloud & Local)*

Applies universally across **coding, research, audits, and personal ops**, paired with the **Poteto Pyramid** (do not build scripts for true one-offs). Walk top-to-bottom and stop at the lowest layer that solves the task reliably:

1. **Layer 0 — Deterministic Scripts (`$0` ongoing tokens):**
   - Prefer deterministic cron scripts, SQL queries, linters, typecheckers, formatters, and CLI checks over repeatedly invoking an LLM (skip scripting true one-offs).
   - Use an LLM only to author/maintain the script or triage genuine anomalies that deterministic checks flag.
2. **Layer 1 — Local AI (Mandatory Privacy & Routine Default):**
   - **Mandatory** for sensitive PII/private files (`data/private/`, `personal/`), uncensored or defensive-security topics, routine drafting/OCR/summarizing, and solo sandbox projects.
   - Route using the active machine profile's local slots:
     - **Fast `100% GPU` model:** Quick Q&A, routine drafting, and small edits.
     - **Heavy MoE / reasoning model:** Deeper code generation, math, and multi-step analysis.
     - **Dedicated `-vision` model:** Exact local OCR and private image inspection.
   - **Hard Tool Air-Gap (Non-Negotiable):** Never connect uncensored or abliterated weights to shell execution, file-write tools, `.env`/secrets access, or MCP servers. Connect **stock, vetted weights only** to tool-calling agents.
   - **Local-Model Script Hygiene:** When calling local models from scripts, (a) unload the model in a `try/finally` block after scripted runs so VRAM is released, (b) set `max_tokens >= 2048` for local thinking/reasoning models so thinking tokens do not truncate the final answer, and (c) explicitly decode HTTP/subprocess responses as UTF-8 on Windows PowerShell 5.1.
   - **Plain-English Command Guardrail:** Require local agents to print 1 plain-English sentence explaining each terminal command before requesting approval.
3. **Layer 2 — Cloud Frontier Escalation & De-Escalation (Bidirectional, Always PII-Sanitized):**
   - Strip or anonymize all PII, secrets, and local user paths before sending context to any cloud model.
   - **Local -> Cloud Escalation Triggers:** Escalate explicitly for:
     1. **Live external API/docs verification** (unfamiliar pipelines, changing APIs, or frameworks needing current doc checks),
     2. **2-strike debug loop** (anytime a local model loops twice on the same failure without narrowing the root cause),
     3. **3-strike repeat-action / compaction-loop cap** (if a local agent repeats the same action/tool call 3 times in a row, or triggers 2 consecutive context compactions while re-reading the same spec file, stop and escalate to Cloud — or re-issue a smaller inline micro-task per `tdd-and-minimal-code` Section 2),
     4. **`>20`-step multi-file refactors or complex visual UI** (dense visual charts, layouts, or multi-file architectural changes), or
     5. **Final pre-merge gate** (fresh `deslop-and-review` + `security-audit` on the PII-sanitized feature-branch diff against `main`).
   - **Cloud -> Local De-Escalation Rule:** When a task starts in Cloud for planning or live-doc checks, once the approved plan is saved to `docs/active/<feature>-plan.md` with zero live-doc unknowns left, stop coding in Cloud and hand the user a self-contained **"Slice 1 Local Prompt"** pointing at `docs/active/<feature>-plan.md` so implementation drops back to `$0` local AI.

## App-Runtime AI Rule (Pluggable Local/Cloud Adapter)

When a built application genuinely requires AI at runtime (after ruling out Layer 0 deterministic scripts), route all runtime model calls through **one pluggable OpenAI-compatible adapter** configured strictly via environment variables — never hardcode vendor SDK lock-in or specific model names in application code, shared skills, or docs:

- `AI_PROVIDER=local|cloud`
- `AI_BASE_URL` (endpoint URL for the selected local server or cloud provider)
- `AI_MODEL` (concrete model ID supplied in local `.env` or per-machine config, never hardcoded in templates)
- `AI_API_KEY` (placeholder in `.env.example`; real key only in gitignored `.env` or secret store)

**Default Configuration by Context:**
- **Personal / Self-Hosted Default:** Set `AI_PROVIDER=local` by default so private data stays local at `$0` ongoing API cost, with `AI_PROVIDER=cloud` available as an explicit escalation switch when needed.
- **Sanitized Public / Portfolio Default:** Default `.env.example` and quickstart docs to `AI_PROVIDER=cloud` (**BYOK** — Bring Your Own Key, placeholder key only) so anyone cloning the repo can run it without local GPU setup, and document `AI_PROVIDER=local` as a **1-setting switch**.

## Reasoning Effort Heuristic *(Living Heuristic — Cloud & Local)*

Match effort tier to the phase of work rather than running maximum effort everywhere:

1. **Interview & Planning:** `high` effort (catch ambiguity and bad architecture before writing code).
2. **Implementation:** `low` or `medium` effort on well-scoped vertical slices.
3. **Human Review:** Quick human check of diff and behavior.
4. **Verification & Security Review:** `high` effort (fresh review pass and adversarial checks).

- **Reserve `extra high` / `max` strictly for rare exceptions:** Never use `extra high` / `max` as a default — reserve it strictly for genuinely stuck bugs or high-stakes audits.
- **Dual-model Planner/Executor routers:** Changing the router's effort control adjusts the **Planner only** while keeping the **Executor** strong automatically — match Planner effort to phase (`low`/`medium` for routine edits and scoped slices; `high` for planning, unfamiliar architecture, and review; rare `extra high` for stuck bugs or high-stakes audits).
- **Cache-Cliff Exception:** Never recommend switching model family solely for the final 1–2 ack/wrap-up turns of a `>100K`-token chat — changing models invalidates the prompt prefix cache and costs more than finishing in place.
- Respect any model-specific effort caveats documented in the active machine profile (for example, models whose reasoning mode degrades at extreme caps or requires specific flags).

## Per-Subagent Model Routing

Default to single-agent execution (do not spawn subagents unless permitted for read-only research, review, or isolated non-overlapping work). When spawning permitted read-only or review subagents on harnesses that support per-subagent model selection, **always pass an explicit model tier tag (never leave blank)**:
- **Routine read-only lookups:** Route to fast/cheap tiers (e.g., `flash` / `flash_lite`).
- **Fresh Two-Desk review & security audits:** Route to deep tiers (e.g., `pro` / high-reasoning tier).

## Proactive 1-Line Model/Effort Tip

Do not wait to be asked before recommending a cheaper or stronger setup. Append a 1-line `Model/Effort Tip:` — using generic `Layer 0/1/2` + effort tiers (`low`/`medium`/`high`), or concrete model slots when defined in an active machine profile or global preferences (including `Stay on current model/effort` when the current setup fits) — **strictly on Turn 1, at phase transitions, or when a clear mismatch/trigger occurs** (skip nagging repeats on routine mid-phase turns):
- **Turn 1 & clear effort mismatches:** Call out immediately when the active model/effort is visibly overkill (for example, `high` effort on a frontier model for a small docs edit, mechanical PR merge, or boilerplate — subject to the **Cache-Cliff Exception** above) or underpowered.
- **Phase transitions:** Remind when work moves between Planning (`high`), Implementation (`low`/`medium`, or local Layer 1 once a plan is saved), and Fresh Review / Security Audit (`high`).
- **Never step down before Planning finishes:** Do not recommend dropping from `high` to `low`/`medium` while a new task or non-trivial change is still entering or inside Planning — wait until the plan is finalized and approved so edge cases are caught once instead of triggering re-planning.
- **Auto-routing Planner/Executor modes:** When an automatic Planner/Executor router is already active, skip redundant cloud Planning <-> Implementation switch nags. Confirm staying on the auto-router (calling out Planner effort mismatches if exposed) unless dropping to Layer 0 deterministic scripts / `$0` local AI (privacy/PII or a saved plan ready for local coding), stepping down for a tiny 1-turn task, or escalating to a stronger planner or fresh cross-model review.
- **Escalation or privacy triggers:** Flag when a local model hits the 2-strike debug cap or 3-strike repeat-action / compaction-loop cap, live external API/doc verification is needed, or sensitive/private data enters a cloud chat.
