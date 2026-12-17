# Private Real Data (`data/private/`)

> **GITIGNORED BY DEFAULT:** Every file you place inside `data/private/` (except this `README.md`) is **automatically blocked by `.gitignore`** so your real personal numbers NEVER reach GitHub.

## Recommended Usage

- Point your app's local `.env` (`APP_DATA_DIR`) either to this gitignored folder OR directly to your synced private backup folder outside Git (for example, `OneDrive/Private-App-Data/<app-name>/` so an SSD failure never wipes your real numbers).
- Before pushing any repo to GitHub, run `git status` (or our `security-audit` skill) to double-check that zero real data files are staged.
