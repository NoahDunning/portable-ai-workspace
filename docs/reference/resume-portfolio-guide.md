# Resume & Portfolio Showcase Guide

How to present **Portable AI Workspace** and the configurable software projects you spawn from it so hiring managers and technical recruiters immediately see real software engineering discipline — not raw "vibe coding."

## Why Recruiters Care About This

In 2026+, almost anyone can prompt an AI to spit out a fragile demo. Engineering teams hire people who know how to build **reliable, maintainable, secure, verifiable software** with AI:

- **Harness & Context Engineering:** Deliberate context budgeting (`AGENTS.md` <=120 lines backed by ETH Zurich empirical findings), progressive disclosure skills, and lifespan-sorted documentation.
- **Deterministic Quality Gates:** Test-driven development (`tdd-and-minimal-code`), Two-Desk Fresh Review (Spec + Standards), automated proof-before-done verification, and two-pass security auditing.
- **Architectural Transparency:** Concise Architecture Decision Records (`docs/decisions/`) showing *why* tradeoffs were made — not just code dumped into a repo.
- **Data Privacy Hygiene:** Clean separation between public sanitized demo datasets (`data/sample/`) and gitignored real personal data (`data/private/`).
- **Cross-OS & Cross-Tool Portability:** Zero-symlink Git hygiene (`.gitattributes` LF), zero vendor lock-in across Antigravity, Claude Code, Codex, Cursor, and Copilot.

## Resume Bullet Templates (Customize With Real Metrics As You Ship Apps)

- *Designed and open-sourced a cross-OS (Windows/macOS/Linux), model-agnostic AI software workspace (`AGENTS.md` + `.agents/skills/`), integrating TDD, two-pass security auditing, Architecture Decision Records, and lifespan-based documentation to reduce AI code drift.*
- *Engineered a configurable `<App Name>` PWA with strict separation between sanitized public demo data (`data/sample/`) and private user storage, backed by automated tests, deterministic verification checklists, and zero-dependency portability.*
- *Built a dual-mode onboarding wrapper (plain-English quickstart + zero-dependency offline interactive `guide.html`) enabling both developers and non-technical users to adopt and safely migrate existing workspaces without data loss.*

## Checklist Before Sharing Any Spawned Project With Recruiters

1. **Run `security-audit`** to confirm zero leaked API keys, personal emails, real financial numbers, or hardcoded `C:\Users\...` paths.
2. **Confirm `LICENSE` + Recruiter Evaluation Notice** is visible at the top of `README.md` so hiring managers know they are explicitly permitted to clone and run your project locally.
3. **Include a 1-command local run + realistic `data/sample/` dataset** (and a live hosted demo URL once deployed, e.g., on GitHub Pages, Cloudflare Pages, Vercel, or your own server!).
4. **Add 1–2 real ADRs in `docs/decisions/`** explaining your hardest engineering tradeoff on that app — interviewers love asking about ADRs!
5. **Pin your top 4–6 repositories** on your GitHub profile with crisp 1-line descriptions and screenshots/GIFs in every `README.md`.
