# Optional Module: AI Evals & Quality Gates (`ai-evals/`)

> **Dormant by Default:** Plug this module **only** into future spawned projects that call an AI/LLM at runtime (for example, RAG / document Q&A apps, chatbots, or AI extraction pipelines). Leave it completely untouched for normal deterministic software projects.

## Why Normal Unit Tests Are Not Enough (Plain English)

Normal software tests check exact answers (`2 + 2 == 4`). When an app calls an AI model at runtime, two good answers can use different words — and a small prompt or search tweak can silently break citations, double latency, or make the model hallucinate.

An **AI eval** (evaluation) is an automated scorecard that runs your AI feature against a fixed set of real test questions and fails the build (`exit 1`) if quality, speed, or cost slips.

---

## 1. Golden Dataset (`evals/golden_set.json`)

Copy [golden_set.example.json](./golden_set.example.json) into your spawned project as `evals/golden_set.json` (using sanitized sample inputs, never real private data). Aim for 15–50 realistic test cases covering:

- **Grounded Q&A cases:** Questions whose answer exists in your sample documents, with expected citation/chunk IDs.
- **Structured output cases:** Prompts that must return valid JSON matching a strict schema.
- **Unanswerable trap questions (`"should_abstain": true`):** Questions whose answer is *not* in the documents — proving your app says *"I don't know"* instead of making up a plausible-sounding hallucination.

---

## 2. Two-Tier Grading (Code First, Binary LLM Judge Second)

Always grade in two layers so checks stay fast, cheap, and honest:

### Tier 1 — Deterministic Code Checks (Always Run First)
Run fast, zero-cost code assertions before spending a single extra model token:
- **Exact citations / source IDs:** Confirm the response cites the required document or chunk ID.
- **JSON & schema validity:** Parse structured responses and check required fields, types, and enum values.
- **Retrieval vs. Generation split (for RAG apps):** Grade **retrieval** (did search return `expected_chunk_ids`?) separately from **generation** (did the LLM answer faithfully from those chunks?). If retrieval fails, fix search/chunking; if retrieval succeeds but the answer is wrong, fix the prompt or model.
- **Tail latency (`p95`) & token cost per answer:** Track the 95th-percentile response time (the slow tail real users feel) and estimated cost per answer so prompt edits never quietly blow up speed or API bills.

### Tier 2 — Optional Strict Binary `PASS`/`FAIL` LLM-as-a-Judge
Use an LLM judge **only** for open-ended prose answers where naive substring matching breaks in two opposite ways:
- **False alarms:** A correct answer phrased differently fails a strict keyword check.
- **Sneaky false passes:** A wrong answer passes a keyword check because it contains the word (for example, *"Refunds are NOT allowed within 30 days"* matching `"30 days"`).

**Judge Guardrails:**
- Require a strict binary **`PASS` or `FAIL`** verdict plus a 1-sentence reason tied to the case's `rubric` — avoid fuzzy 1–5 scales that drift between runs.
- Never use an LLM judge for checks Tier 1 code can already verify deterministically.

---

## 3. Pass/Fail Threshold Gates (`exit 1`)

> **Pluggable Runtime Provider Note:** Run eval scorecards against whichever `AI_PROVIDER` (`local` or `cloud`) is configured through the app's OpenAI-compatible adapter (see [model-and-escalation-router/SKILL.md](../../.agents/skills/model-and-escalation-router/SKILL.md)). Keep sanitized public/portfolio `.env.example` defaults set to `cloud` (BYOK) with `local` documented as a 1-setting switch.

Store your project's minimum passing bars directly in `evals/golden_set.json` under `thresholds` (for example: Tier 1 deterministic pass rate, retrieval hit rate, trap-question abstention accuracy, Tier 2 prose pass rate, max `p95` latency, and max cost per answer).

Your project's eval runner should:
1. Run every case in `evals/golden_set.json` against the real app pipeline.
2. Print a compact scorecard (pass counts, failed case IDs, `p95` latency, average cost).
3. Exit with code **`1`** (`exit 1`) if **any** threshold fails — turning the eval into a hard Feedback Sensor.

Wire that single eval command into your spawned project's `docs/reference/verification.md` so `.agents/skills/verify-work/SKILL.md` executes it automatically before claiming any prompt, retrieval, or model change is complete.

---

## How to Plug In & Unplug Cleanly

- **Plug In (per AI-enabled project):**
  1. Copy [golden_set.example.json](./golden_set.example.json) to `evals/golden_set.json` in your new repo and replace the sample questions with your app's real test cases.
  2. Ask your AI agent to generate a minimal eval runner in your project's language and SDK (following `.agents/skills/tdd-and-minimal-code/SKILL.md`).
  3. Add the eval command to `docs/reference/verification.md`.
- **Clean Unplug:** Delete `evals/` and remove the eval command from `docs/reference/verification.md`. Zero impact on the core workspace.
