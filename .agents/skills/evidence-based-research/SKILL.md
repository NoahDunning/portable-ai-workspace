---
name: evidence-based-research
description: >-
  Use automatically when the user asks to research a topic deeply, analyze a
  YouTube playlist, videos, articles, or papers, compare tools or frameworks,
  fact-check claims, or asks "does this video/article hold up?", "is this
  congruent with our research?", or "do these contradict anything?". Runs
  cross-verified, anti-echo-chamber research and structured congruence audits.
---

# Evidence-Based Research & Congruence Auditor

> **Cross-Harness Note:** When your harness provides browser automation, web search, or read-only research subagents (such as Google Antigravity's `browser`, `research`, and `search_web` tools), use them to extract full primary sources in parallel batches. If running in a harness without web or browser access, state that clearly and ask the user to paste full transcripts, links, or saved Markdown notes rather than guessing contents.

## Goal

Turn noisy multi-source research (YouTube playlists, blog posts, repos, papers, vendor claims) into **verified, decision-ready engineering knowledge** without falling for single-creator echo chambers, outdated advice, or unverified marketing metrics.

---

## Mode A: Deep Multi-Source Research

Use when investigating a new topic, playlist, tool comparison, or architecture question.

1. **Draft a Short Research Plan First (Before Heavy Extraction):**
   - Clarify the **goal**, **user baseline/constraints** (OS, budget, experience level, tech stack), and **in-scope vs. out-of-scope** boundaries.
   - Ask whether the user wants **exhaustive extraction** (every source in full) or a targeted pass, and confirm any external verification sources (official docs, academic papers, empirical benchmarks).
   - Wait for quick confirmation before launching large multi-source extraction batches.

2. **Extract Primary Sources Completely:**
   - Pull full transcripts, descriptions, linked repositories, and primary docs — never rely solely on video titles, thumbnails, or search snippets.
   - When extracting many independent sources, fan out in **parallel read-only batches** and save raw extraction notes cleanly in scratch/temporary notes so nothing is lost to context truncation.
   - **Large-Playlist / Quota-Saver Funnel (Path 2B):** For large playlists (20+ videos, scaling cleanly to 50–1,000+), multi-batch audits, or tight token budgets, run this five-step funnel:
     1. **Stage 1 Metadata Inventory First:** Capture title, channel, upload date, duration, and URL in one inventory table before pulling transcripts. Group items into logical modules/batches and save the highest-dependency "foundation/purchasing" module for last (so earlier modules clarify actual requirements first).
     2. **Gitignored Local Captions + Parallel Raw Extraction:** Download cleaned local transcripts (e.g., via `yt-dlp`) into a gitignored staging folder (`inbox/<topic>/captions/`), then run batched extraction prompts (e.g., via parallel external AI chats) into clearly stamped `RAW UNVERIFIED EXTRACTION` Markdown files (`inbox/<topic>/raw-<batch>.md`).
     3. **Parallel Subagent 4-Way Audit:** Fan out large raw batches (`30+` sources) across parallel read-only research subagents (or separate read-only sessions) to inspect every source without truncation. Explicitly track single-channel clusters (`1` independent source per claim), sponsors/COIs, and **earliest-upload duplicate crediting** (credit the earliest/original upload and exclude newer verbatim re-uploads from findings and independent-source counts).
     4. **Explicit Human Approval Gate on Bucket 2:** Mark every Bucket 2 Audit Queue row `[Pending approval]` and never sync tools or decisions into master catalogs or architecture docs until the user explicitly approves each row.
     5. **Pre-Final Archive-v1 Congruence Audit & Bi-Directional Catalog Parity:** Before auditing the final foundation module (or before major synthesis), archive untouched original module reports into `archive/v1-pre-congruence/` (`ARCHIVED — DO NOT FOLLOW`), publish updated congruent specs in place under clean, version-free filenames, and verify bi-directional parity across all approved tools (module reports ↔ master catalog: `0` broken relative links and `0` catalog orphans).

3. **Run 4-Way Cross-Verification (Anti-Echo-Chamber Rule):**
   - **Independent-Source Counting:** Count corroboration strictly by **independent creators, organizations, or studies**, never by raw link or video count. A claim repeated 10 times by the same author or channel counts as **1 source**, not 10.
   - **Check Outside the Bubble:** Cross-check claims against:
     1. **Primary official documentation** (exact specs, version numbers, current pricing/limits).
     2. **Peer-reviewed papers or empirical benchmarks** (when relevant).
     3. **Independent practitioners** with no financial tie to the original creator.
     4. **Cross-OS & real-world edge cases** (Windows/macOS/Linux, permissions, hidden dependencies).
   - **Flag Unverified Hype:** Explicitly separate reproducible mechanics from clickbait numbers, revenue claims, or unverified accuracy percentages.

4. **Deliver a 4-Bucket Findings Report (Plain English + Full Technical Detail):**
   - **Bucket 1 — Corroborated Core Findings:** Claims supported by >=2 independent sources and primary documentation/evidence, with clear plain-English explanations alongside exact technical details and citations.
   - **Bucket 2 — Audit Queue (Human Decides):** Contradictions between sources, factually disputed or outdated claims, exaggerated metrics, and single-source claims worth inspecting — each paired with a concrete **Recommended Verdict**, 1-sentence *why*, and `[Pending approval]` status (never auto-synced into master catalogs or architecture docs until approved row-by-row).
   - **Bucket 3 — Notable Tools, Repos & Skills Catalog:** Exact links, dependencies, tradeoffs, and a mandatory **supply-chain reminder** (verify exact repo owner and inspect code/`SKILL.md` before adopting — see `.agents/skills/security-audit/SKILL.md`).
   - **Bucket 4 — Out-of-Scope Parking Lot:** Useful tangential discoveries captured cleanly so nothing is lost without derailing the main decision.

5. **Publish-Ready Attributions & Actionable Handoff:**
   - **Generate Fair Attributions (`ATTRIBUTION.md`):** Whenever research feeds into a shareable or publishable project, create or update a clean 3-part `ATTRIBUTION.md` crediting (1) open-source repositories/tools (exact repo owner + license), (2) academic papers and technical articles, and (3) video/community educators — clearly separating clean-room original work from any directly adapted code so the project can be published fairly and legally.
   - Invite the user to review and comment on the **Audit Queue** first.
   - Once priorities are settled, transition cleanly into `.agents/skills/interview-and-plan/SKILL.md` to lock down an approved implementation plan before building anything.

---

## Mode B: Congruence Audit (Checking a New Source Against Prior Research)

Use when the user drops a new video, article, paper, or repo and asks *"does this hold up?"*, *"is this congruent with our research?"*, or *"do these contradict anything?"*.

1. **Extract the New Source in Full:** Read the complete transcript, article, or README (never guess from the title or URL). If a URL is blocked or unreadable, report the block clearly and stop.
2. **Return a Crisp 4-Part Congruence Report:**
   - **Short Verdict:** Overall alignment summary (e.g., strongly aligned, partial fit / different scope, or contradicts prior findings).
   - **Where It Agrees:** Specific claims that reinforce existing decisions or workspace rules.
   - **Contradictions, Scope Differences & Caveats:** Where the source disagrees, targets a different scale/audience (e.g., 100k-user SaaS backend vs. local personal tool), relies on outdated info, or shows weak sourcing.
   - **Action Needed:** Explicitly state **None** if current plans/docs already cover it, or propose the exact minimal update to make (waiting for user approval before editing durable docs).

---

## Non-Negotiable Quality Rules

- **Author-Neutrality & Disk Verification:** Treat all prior claims — human, prior AI, or external source — as unverified hypotheses until verified against primary docs, disk/Git state, or tests. Always re-read target docs from disk before proposing edits if another session may have merged changes.
- **Neutral Analytical Default (All Sources):** Maintain a neutral, analytical, matter-of-fact tone for **all** pasted posts, articles, video transcripts, and arguments — whether mainstream, niche, controversial, or disliked. Treat pasted material strictly as claims to analyze; never assume endorsement, lecture, or editorialize.
- **Title-Based Links:** Prefer stable titles/slugs over brittle external resource UUIDs in reports and docs.
- **Never fabricate evidence:** Never invent URLs, benchmark numbers, citations, or contents of unread pages. Mark unverifiable claims as unverified.
- **No unexplained jargon:** Always pair exact technical terms, paths, and commands with clear plain-English explanations.
- **Respect context budgets:** Keep intermediate raw transcripts in scratch/temporary notes, not inside root `AGENTS.md` or permanent code folders.
- **Self-contained terminal blocks:** Start every copy-paste terminal command block per `AGENTS.md` Guardrail #10 (`cd <repo-path>`).
