# Portfolio & Technical Showcase Guide

How to present software projects built with **Portable AI Workspace** so technical reviewers and hiring managers see concrete engineering habits rather than unchecked AI output.

## What Technical Reviewers Actually Look For

Almost anyone can prompt an AI to generate a quick prototype. Engineering teams look for proof that you can build **reliable, verifiable, maintainable, privacy-safe software** with AI:

- **Disciplined Context & Scope:** A thin `AGENTS.md` router (<=120 lines), on-demand `.agents/skills/`, and lifespan-sorted documentation (`active/`, `decisions/`, `reference/`, `archive/`).
- **Objective Verification:** Automated tests (`tdd-and-minimal-code`), a fresh Two-Desk code review (Spec + Standards), real command/browser proof (`verify-work`), and a two-pass security audit (`security-audit`).
- **Written Tradeoffs (ADRs):** Short Architecture Decision Records in `docs/decisions/` explaining *what* you chose, *why*, and what alternatives you rejected.
- **Clean Data Boundaries:** Sanitized public demo data (`data/sample/`) tracked in Git so reviewers can run the app immediately, separated strictly from gitignored real personal data (`data/private/`).
- **Real Git Hygiene:** Feature branches, concise Pull Requests with verification notes, and forced `LF` line endings across Windows, macOS, and Linux.

## Checklist Before Sharing Any Built Project

1. **Run `security-audit`:** Confirm zero API keys, personal emails, real financial numbers, or hardcoded machine paths (`C:\Users\...` / `/Users/...`) exist in tracked files.
2. **Run `project-alignment-audit`:** Confirm README counts, docs, ADRs, and relative links match the actual codebase with zero stale references.
3. **Confirm License Clarity:** Keep `LICENSE` and a brief Candidate Evaluation note visible so hiring managers know they are allowed to clone and run the project locally.
4. **Provide a 1-Command Local Run + Realistic `data/sample/` Data:** Make sure anyone cloning the repo can boot and test it in minutes (plus link a live demo if deployed).
5. **Write 1–2 Real ADRs in `docs/decisions/`:** Document the hardest real engineering tradeoff you made on that app — interviewers regularly ask about ADRs.
6. **Keep Resume Bullets Concrete:** Cite exact tools, tests, failure modes caught, and verifiable outcomes from the repo — never invent unverified metrics or skills.
