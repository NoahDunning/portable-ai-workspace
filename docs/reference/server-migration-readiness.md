# Future Server & Multi-Device Migration Readiness

This workspace is designed today so that when you later migrate away from OneDrive or third-party cloud tools onto **your own self-hosted home server + off-site cloud backup** (accessible from multiple computers and phones), you incur **near-zero technical debt**.

## Why Our Current Split Migrates Cleanly

| Layer | Today (Zero Extra Cost) | Future Self-Hosted Server + Cloud Backup | Migration Effort |
| :--- | :--- | :--- | :--- |
| **Code & AI Workspace Repos** | Local `Projects/` + GitHub (Public Template + Private Hub) | Add a second Git remote (e.g., self-hosted **Gitea / Forgejo** over Tailscale/WireGuard) while keeping GitHub as off-site mirror | **~5 minutes** (`git remote add`) |
| **Private Non-Git Data (`data/private/`)** | `OneDrive/Private-App-Data/` (SSD-safe, outside `.git`) | Replace OneDrive with self-hosted **Syncthing / Nextcloud** on home server + encrypted off-site backup (**Restic / Borg** to Backblaze B2 or cloud drive) | **Copy folder, update 1 `.env` path** |
| **Configurable Portfolio Apps** | Local browser / static or hosted **PWAs** (Windows, Mac, Linux, Phone) | Package as lightweight Docker containers or static sites served by your home server (Caddy/Nginx + HTTPS) + off-site DB/file backup | **Clean containerization — no platform lock-in** |
| **Mobile Access** | GitHub Mobile + Antigravity Web Remote PWA + installed app PWAs | Same PWAs pointed at your server URL (via Tailscale/Cloudflare Tunnel or public HTTPS domain) | **Zero app rewrite** |

## Design Habits That Keep Migration Painless

1. **Keep app data in plain, portable formats** (JSON, CSV, SQLite) referenced via environment variables (`APP_DATA_DIR` in `.env`) — never hardcoded to OneDrive or `C:\Users\...`.
2. **Never put `.git` folders inside file-sync tools** (OneDrive today, or Syncthing/Nextcloud tomorrow) — sync Git with **Git**, sync raw private files with your **file sync / encrypted backup tool**.
3. **Follow the 3-2-1 Backup Rule** when you build your server: **3** copies of important data, on **2** different media (PC + Server), with **1** off-site encrypted cloud backup (so fire, theft, or SSD failure never wipes your work).
