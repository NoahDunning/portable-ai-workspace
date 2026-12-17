# Attribution & Acknowledgments

All files in **Portable AI Workspace** are **clean-room original works** authored from scratch by Noah Dunning to maintain clear licensing and zero external code bloat. However, great engineering stands on the shoulders of open-source builders, researchers, and educators who shared their ideas openly. Credit is due to every source below.

---

## 1. Open-Source Projects & Skill Frameworks That Inspired Our Patterns

| Project / Author | Repository / Link | Concept(s) Adapted (Clean-Room) |
| :--- | :--- | :--- |
| **Jake Van Clief & David McDermott** (`icm-architect`) | `https://github.com/RinDig/icm-architect` | Interpretable Context Methodology (ICM), plain-folder routing, Walk Test, stage contracts, and human check gates |
| **Matt Pocock** (`mattpocock/skills`) | `https://github.com/mattpocock/skills` | Decision-tree design interviewing (`grill-me`), vertical-slice TDD, `GLOSSARY.md` canonical terms, Two-Desk Fresh Review (Spec + Standards), Merge Danger, `/retro` with human approval, and plain-English decoding |
| **Lauren Tan / `poteto` & Cursor** (`cursor/plugins` — `pstack`, `deslop`, `create-verification-skill`) | `https://github.com/cursor/plugins` | The Poteto Pyramid (deterministic checks > prose), diff-based anti-slop cleanup, and per-app verification skill generation |
| **Dietrich Gebert** (`ponytail`) | `https://github.com/DietrichGebert/ponytail` | YAGNI minimalism decision ladder preventing AI over-engineering without cutting tests or security |
| **Cloudflare** (`security-audit-skill` & `oxlint-config`) | `https://github.com/cloudflare/security-audit-skill` | Two-pass adversarial security audit (independent verifier filtering false positives) and permanent static linting |
| **Jesse Vincent (`obra`)** (`superpowers`) | `https://github.com/obra/superpowers` | Systematic root-cause debugging and verification-before-completion discipline |
| **Paul Bakaus (`impeccable`), Jakub Krehel, & Emil Kowalski** | `https://github.com/pbakaus/impeccable`, `https://github.com/jakubkrehel/skills`, `https://github.com/emilkowalski/skills` | Optional 3-step frontend UI anti-slop workflow documented in `optional-modules/frontend-ui/` |
| **Google Colab** (`colab-mcp`) & **tt-a1i** (`archify`) | `https://github.com/googlecolab/colab-mcp`, `https://github.com/tt-a1i/archify` | Optional cloud GPU offload and interactive HTML architecture diagram workflows documented in `optional-modules/` |
| **Open Standards Communities** (`AGENTS.md`, `agentskills.io`, Model Context Protocol) | `https://agents.md/`, `https://agentskills.io/`, `https://modelcontextprotocol.io/` | Cross-harness interoperability standards for repository instructions, progressive-disclosure skills, and external tool connectors |

---

## 2. Academic Papers & Authoritative Engineering Literature

- **Gloaguen et al. (ETH Zurich / LogicStar, Feb 2026):** *Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?* (`arXiv:2602.11988`) — empirical proof that bloated/auto-generated context files degrade task success and raise token cost by 20%+.
- **Lulla et al. (2026):** *On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents* (`arXiv:2601.20404`) — empirical measurement of ~28.6% median runtime reduction and ~16.5% output token savings from concise, well-scoped context files.
- **Li et al. (2025/2026):** *Agent READMEs: An Empirical Study of Context Files for Agentic Coding* (`arXiv:2511.12884`) — revealed that ~85% of open-source context files omit security and performance guardrails, directly motivating our mandatory security section.
- **Liu et al. (Stanford / UC Berkeley, TACL 2024):** *Lost in the Middle: How Language Models Use Long Contexts* — U-shaped primacy/recency attention curve.
- **Hong, Troynikov, & Huber (Chroma Research, July 2025):** *Context Rot: How Increasing Input Tokens Impacts LLM Performance* — continuous performance degradation across frontier models as context grows.
- **UC Berkeley et al. (MAST):** *Why Do Multi-Agent LLM Systems Fail?* — taxonomy of specification drift, inter-agent misalignment, and verification breakdowns.
- **SlopCodeBench (March 2026) & *The Debt Behind the AI Boom* (AIDev, 2026):** Empirical benchmarks on long-horizon structural erosion (2.0x), verbosity (2.3x), code smells (89.3%), and the disconnect between test-passing and maintainability.
- **Joel Niklaus (Hugging Face) & Meta-Harness (`arXiv:2603.28052`, 2026):** Demonstrated that deterministic harness code gates transfer cleanly across models while model-specific prompt playbooks do not.
- **Jake Van Clief & David McDermott (March 2026):** *Interpretable Context Methodology: Folder Structure as Agentic Architecture* (`arXiv:2603.16021`).
- **Martin Fowler & Birgitta Böckeler (Thoughtworks):** *Context Engineering & Harness Engineering* (Feed-Forward Guides + Feedback Sensors framework).
- **Anthropic Engineering:** *Building Effective Agents*, *Effective Context Engineering for AI Agents*, and *Equipping Agents for the Real World with Agent Skills* (plus Boris Cherny's 6-month anti-hobbling principle).
- **Cognition Labs:** *Don't Build Multi-Agents* (single-threaded writes vs. read-only helper subagents).
- **Google Cloud:** *Open Knowledge Format (OKF)* (Git-backed Markdown knowledge graphs).
- **Dex Horthy:** "Smart zone" context sizing (~150K) and `show-me` evidence-driven PR framing.
- **Tiago Forte:** PARA organizational thinking (*Projects, Areas, Resources, Archives*).

---

## 3. Video Educators & Community Builders

Special thanks to the independent educators whose public walkthroughs, critiques, and real-world case studies helped pressure-test this workspace across 35 reviewed videos:

- **Alex Brockway** (*AI Code That Works*) — lifespan-sorted `docs/` (`Active`, `Decisions`, `Reference`, `Archive` stamped `do not follow`) and Standing Rule #1 on root router edits.
- **Nick Milo** (*Linking Your Thinking*) — "File Over AI" anti-lock-in philosophy.
- **Jake Van Clief** — ICM folder routing, `Load These | Skip These` tables, and Markdown Mutation Testing.
- **RyMac** — "Desk, Index Card & Numbered Drawers" novice mental model and "One fact, one home" anti-duplication honesty.
- **Lauren Tan** (*AI Engineer* talk) — The Poteto Pyramid, enforceable architecture, and runtime verification.
- **Owain Lewis** (*100x*), **Peter Yang**, & **Jeff Su** — Google Antigravity workflows, `Knowledge Work` layout toggle, privacy opt-outs, dry-run safety gates, `Legacy/` quarantine, natural-speech skill triggers, and Level Set summaries.
- **Duncan Rogoff** — post-session skill extraction and modular context files.
- **The Coding Sloth** & **THE AI WAY** — anti-slop skill categorization and third-party skill supply-chain security warnings.
- **Gabe Sampson** — domain expertise multiplier and critique of blind unverified vibe-coding.
- **Bart Slodyczka** (*Bart Explains Local AI*) & **DIY Smart Code** — empirical local-model quantization, truncation, and embedding RAG reality checks.
- **Travis Automates** — modular `colab-mcp` offload and visual checkpoints.
- **Gus Gale** — *"The structure is the asset. The model is not."*
- **The Hype Kevin**, **IBM Technology** (Martin Keen), **Hugging Face** (Alejandro AO), **Jay E** (*RoboNuggets*), **Nick Saraev**, and **taylorbell-dev** (citing **Joel Hooks**) — harness engineering, Two-Desk Review, anti-hobbling audits, and externalizing personal scratch memory outside shared repos.
