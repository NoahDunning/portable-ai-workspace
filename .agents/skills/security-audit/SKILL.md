---
name: security-audit
description: >-
  Use automatically whenever touching authentication, user input, file paths,
  environment variables/secrets, external APIs, before publishing a repo to
  GitHub, or before installing any third-party AI skill or MCP server (e.g.,
  "is this safe?", "check for secrets", "audit this skill before installing").
---

# Security Audit (Two-Pass Adversarial Review + Skill Supply-Chain Check)

Addresses the documented industry blind spot where ~85% of repository instruction files omit security guardrails.

## Workflow A: Two-Pass Code & Repo Security Audit

### Pass 1 — Vulnerability & Privacy Leak Hunt
Scan modified or public-bound files specifically for:
1. **Secrets & Personal Data Leaks:** API keys, tokens, passwords, `.env` files, personal emails/addresses, real financial or personal records inside public folders (`data/sample/`, `README.md`, committed logs), or hardcoded machine paths (`C:\Users\...`, `/Users/...`).
2. **`.gitignore` Verification:** Run `git status` and `git check-ignore` on `.env`, `data/private/`, and `personal/` to confirm Git deterministically blocks private files.
3. **Common AI-Generated Vulnerabilities:** Path traversal (`../` unvalidated file access), SQL/command injection, unsafe `eval`/shell interpolation, XSS/unsanitized HTML injection, missing auth checks, and overly permissive CORS/permissions.
4. **License, Attribution & Git Identity Check (Before Publishing):** Verify `LICENSE` matches the repository's intended terms (and was not accidentally deleted, overwritten, or left claiming a different owner), scan `README.md`, `ATTRIBUTION.md`, and `docs/` for unintended personal names or leftover template boilerplate, and check `git log --format="%an <%ae>"` to confirm the expected Git identity (for example, GitHub noreply email rather than a personal or cross-account email).
5. **4-Layer Local-Only Visibility Gate (Self-Hosted Services & Private Repos):**
   - **OS / Folder Isolation:** Verify OS user/group permissions or strict folder boundaries isolating private data and runtime configs.
   - **Container Hardening:** Check read-only mounts (`:ro`) where writes are unneeded, `cap_drop: [ALL]`, and `no-new-privileges`.
   - **Network & Endpoint Isolation:** Check `internal: true` no-egress networking where applicable, intentional `127.0.0.1` vs. `0.0.0.0` binding, and separate endpoints for stock tool-calling models vs. uncensored weights.
   - **Remote Repo Visibility Check:** Run `gh repo view --json visibility` before pushing a private or local-only project so visibility is verified rather than assumed.

### Pass 2 — Independent False-Positive Verification
Before alarming the user, re-inspect **every** Pass 1 finding from a skeptical verifier perspective (ideally in a fresh read-only subagent):
- Verify the exact line of code, reachable execution path, and real exploitability.
- Drop speculative/hallucinated findings; rank confirmed issues strictly by severity (**Critical / High / Medium / Low**) with exact file paths, line numbers, and minimal fixes.

> **Runtime Auth Guardrail:** Never dispatch an automated browser subagent to authenticated/password-protected local web apps (causes login walls and password-sharing risk) — give the user concise 3-step manual UI click instructions upfront instead.

## Workflow B: Mandatory Third-Party Skill & MCP Supply-Chain Audit

Because AI skills and MCP servers inherit the broad file and terminal permissions of your coding harness, **NEVER install or run an external skill blindly**. Before adopting any third-party skill:
1. **Verify Exact Repository Owner:** Watch for lookalike/typosquatted scam repositories copying popular skill names.
2. **Read Full `SKILL.md` & Bundled Scripts:** Inspect every shell command, download URL, and instruction — reject obfuscated commands or unexpected outbound network calls.
3. **Check Hidden Side Effects:** Check whether the installer registers `hooks.json` lifecycle hooks, downloads compiled binaries, or enables telemetry by default (for example, `npx skills` requires `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to opt out).
4. **Prefer Clean-Room Distillation:** When only a lightweight Markdown workflow is needed from a permissive open-source repo, consider authoring a clean minimal version in `.agents/skills/` with proper attribution in `ATTRIBUTION.md` rather than pulling in an opaque binary installer.
5. **Optional Local Package-Manager Bouncers:** Alongside verifying exact repo owners, consider using a local package-manager security bouncer (e.g., `AikidoSec/safe-chain` for `npm`/`pnpm`/`pip`) to screen malicious packages before install-time scripts execute.
6. **BYOK Console Ban:** Never paste raw third-party API keys into external hosted web consoles ("Bring Your Own Key" web UIs). Use local environment variables with hard provider spend caps (1 scoped key per tool) or `$0` local models instead.
