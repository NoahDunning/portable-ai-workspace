# Optional Module: Frontend UI Anti-Slop Pack

Plug this module into **web app / PWA projects** (HTML/CSS/JavaScript/TypeScript) to eliminate generic "AI-slop" templates (purple gradients, inconsistent spacing, poor contrast, janky animations).

## Recommended 3-Step Frontend Polish Pipeline

1. **Design Direction & Slop Detection:**
   - Pure-Markdown option: Define a concise `docs/reference/design-tokens.md` (color palette, typography scale, spacing, anti-patterns) before coding.
   - Optional CLI skill (`pbakaus/impeccable`, Apache 2.0, requires **Node.js 18.19+**): `npx impeccable install` (20+ design critique/audit commands + 62 slop-detector rules).
2. **UX, Accessibility, Typography & Color Polish:**
   - `jakubkrehel/skills` (MIT, pure Markdown `SKILL.md` — `better-interface`, `better-accessibility`, `better-typography`, `better-colors`, `better-ui`). Audit `SKILL.md` first or clone cleanly via `git clone https://github.com/jakubkrehel/skills.git`.
3. **Purposeful Motion & Animation Cleanup:**
   - `emilkowalski/skills` (MIT, pure Markdown `SKILL.md`) — adds subtle purposeful motion and removes distracting bloat animations.

## Permanent Static Linting (JS/TS Projects)

Post-hoc cleanup skills help, but permanent linters enforce quality *before* code runs:
- **Cloudflare `oxlint-config`** (requires **Node.js 22.18+ or 24+** inside a JS/TS project): enforces strict type safety, promise handling, and clean imports at millisecond speed.

## Privacy & Supply-Chain Reminder

- Run `.agents/skills/security-audit/SKILL.md` (Workflow B) before installing any external skill.
- If you ever use Vercel's `npx skills` CLI installer, opt out of default telemetry by setting `DISABLE_TELEMETRY=1` (or `DO_NOT_TRACK=1`) in your environment first.
