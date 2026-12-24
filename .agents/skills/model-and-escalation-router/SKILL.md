---
name: model-and-escalation-router
description: >-
  Use automatically when deciding between a deterministic script, a local AI
  model, or a cloud frontier model, choosing a reasoning effort level, handling
  sensitive/private files or local OCR, or escalating when a local model stalls
  (e.g., "which model should I use?", "should this run locally?", "what effort
  level?", "escalate to cloud").
---

# Model, Harness & Escalation Router

Choose the cheapest, safest, and most reliable execution layer — without hardcoding volatile model versions, hardware specs, or machine names.

> **Living Heuristics Notice:** All model-behavior heuristics below (routing thresholds, context-window assumptions, effort tiers, and loop caps) apply to **both cloud and local models** and are **living heuristics subject to re-testing and pruning during Mode 5 (6-Month Anti-Hobbling Audit)** in `.agents/skills/workspace-architect/SKILL.md` as models improve.

## Machine-Agnostic Rule (Read Active Profile First)

Never hardcode specific model tags, VRAM numbers, or single-machine specs in shared skills or docs. If the workspace contains per-machine profiles (for example, `personal/machines/*.md` or local machine docs stamped `Living State — Subject to Change`), read the active machine profile to resolve concrete local model slots, hardware limits, and model-specific caveats.

## 3-Layer Decision Ladder *(Living Heuristic — Cloud & Local)*

Walk top-to-bottom and stop at the lowest layer that solves the task reliably:

1. **Layer 0 — Deterministic Scripts (`$0` ongoing tokens):**
   - Prefer deterministic cron scripts, linters, typecheckers, formatters, and CLI checks over repeatedly invoking an LLM.
   - Use an LLM only to author/maintain the script or triage genuine anomalies that deterministic checks flag.
2. **Layer 1 — Local AI (Mandatory Privacy & Routine Default):**
   - **Mandatory** for sensitive PII/private files (`data/private/`, `personal/`), uncensored or defensive-security topics, routine drafting/OCR/summarizing, and solo sandbox projects.
   - Route using the active machine profile's local slots:
     - **Fast `100% GPU` model:** Quick Q&A, routine drafting, and small edits.
     - **Heavy MoE / reasoning model:** Deeper code generation, math, and multi-step analysis.
     - **Dedicated `-vision` model:** Exact local OCR and private image inspection.
   - **Hard Tool Air-Gap (Non-Negotiable):** Never connect uncensored or abliterated weights to shell execution, file-write tools, `.env`/secrets access, or MCP servers. Connect **stock, vetted weights only** to tool-calling agents.
3. **Layer 2 — Cloud Frontier Escalation (Explicit & PII-Sanitized):**
   - Strip or anonymize all PII, secrets, and local user paths before sending context to any cloud model.
   - Escalate explicitly for:
     - `>20`-step multi-file architecture refactors,
     - Dense visual charts, layouts, or complex diagrams,
     - Unfamiliar pipelines, APIs, or frameworks,
     - Security-critical code or architecture reviews, or
     - Anytime a local model loops twice on the same failure without narrowing the root cause.

## Reasoning Effort Heuristic *(Living Heuristic — Cloud & Local)*

Match effort tier to the phase of work rather than running maximum effort everywhere:

1. **Interview & Planning:** `high` effort (catch ambiguity and bad architecture before writing code).
2. **Implementation:** `low` or `medium` effort on well-scoped vertical slices.
3. **Human Review:** Quick human check of diff and behavior.
4. **Verification & Security Review:** `high` effort (fresh review pass and adversarial checks).

- Avoid blanket `max` effort unless task difficulty genuinely requires it.
- Respect any model-specific effort caveats documented in the active machine profile (for example, models whose reasoning mode degrades at extreme caps or requires specific flags).
