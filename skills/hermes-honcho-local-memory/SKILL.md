---
name: hermes-honcho-local-memory
description: Use when setting up, configuring, autostarting, or troubleshooting a local Honcho memory server for Hermes Agent, especially under WSL with Docker Compose and systemd user services.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [hermes, honcho, memory, docker-compose, systemd, wsl, troubleshooting]
    related_skills: [hermes-agent, systematic-debugging]
---

# Hermes Honcho Local Memory

## Overview

This skill captures the reusable workflow for running Honcho locally as Hermes Agent's memory provider. It is intentionally class-level: use it for local Honcho setup, non-conflicting port selection, Hermes memory-provider configuration, gateway/systemd autostart, and startup troubleshooting.

Default Zeo/Rosalia local setup discovered in this environment:

- Honcho API: `http://127.0.0.1:8473`
- User systemd service: `honcho-local.service`
- Compose directory: `~/.hermes/honcho`
- Hermes memory provider: `honcho`

Do not assume those paths on other machines; verify first.

## When to Use

Use this skill when the user asks to:

- Set up Honcho locally for Hermes memory.
- Run Honcho on a unique port instead of common dev ports like `8000`.
- Make Honcho start when Hermes or the gateway starts.
- Configure Hermes to use Honcho as a memory provider.
- Troubleshoot Honcho API/container health failures.
- Verify that Hermes can reach local Honcho.

Do not use this skill for unrelated memory providers such as Mem0, Hindsight, Supermemory, or built-in-only memory unless the task is a migration/comparison involving Honcho.

## Preferred Local Port Strategy

Avoid common development ports such as:

- `3000`, `5173` — common Vite/React dev servers
- `5000`, `5050` — common Flask/API dev servers
- `8000`, `8080` — common Django/FastAPI/dev servers
- `5432`, `6379` — Postgres/Redis defaults

For Honcho local API, prefer a distinctive high-ish port. In Zeo's setup, use:

```text
8473
```

Bind to localhost only:

```yaml
ports:
  - "127.0.0.1:8473:8000"
```

## Setup Workflow

### 1. Verify Prerequisites

Use the live system, not memory:

```bash
docker info
systemctl --user status
hermes memory status
```

Under WSL, Docker Desktop must be running and WSL integration must be available. If systemd user services are used, WSL needs systemd support.

### 2. Configure Docker Compose

Honcho should run from a stable directory, commonly:

```text
~/.hermes/honcho
```

Typical local Compose concerns:

- API bound to `127.0.0.1:<unique-port>:8000`.
- Postgres and Redis either unexposed or bound to localhost-only alternate ports.
- A persistent Postgres volume.
- A persistent Redis volume if Redis state matters.
- `.env` present if provider/config values are required.

### 3. Configure Hermes Memory Provider

Set Hermes to use Honcho:

```bash
hermes config set memory.provider honcho
hermes config set honcho.base_url http://127.0.0.1:8473
```

Verify:

```bash
hermes memory status
```

Expected shape:

```text
Provider: honcho
Plugin: installed ✓
Status: available ✓
```

### 4. Create a User systemd Service

A durable local service can be installed as:

```text
~/.config/systemd/user/honcho-local.service
```

Use a wrapper script such as:

```text
~/.hermes/services/honcho-local.sh
```

The wrapper should support at least:

```bash
honcho-local.sh check
honcho-local.sh up
honcho-local.sh down
```

A basic service shape:

```ini
[Unit]
Description=Local Honcho memory server for Hermes
After=network-online.target docker.service docker-desktop.service
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=%h/.hermes/honcho
ExecStartPre=%h/.hermes/services/honcho-local.sh check
ExecStart=%h/.hermes/services/honcho-local.sh up
ExecStop=%h/.hermes/services/honcho-local.sh down
Restart=no
TimeoutStartSec=0

[Install]
WantedBy=default.target
```

Then:

```bash
systemctl --user daemon-reload
systemctl --user enable honcho-local.service
systemctl --user start honcho-local.service
```

### 5. Make Gateway Start Honcho

If the Hermes gateway should start after Honcho, add a user-service drop-in:

```text
~/.config/systemd/user/hermes-gateway.service.d/10-honcho.conf
```

Recommended contents:

```ini
[Unit]
Wants=honcho-local.service
After=honcho-local.service
```

Then reload systemd:

```bash
systemctl --user daemon-reload
```

Use `Wants=` instead of `Requires=` unless a hard failure should prevent gateway startup entirely.

## Verification Checklist

Run the checks and ground the final answer in their outputs:

```bash
curl -fsS http://127.0.0.1:8473/health
systemctl --user is-active honcho-local.service
systemctl --user is-enabled honcho-local.service
cd ~/.hermes/honcho && docker compose ps
hermes memory status
systemctl --user cat hermes-gateway.service
```

Expected healthy output:

```text
{"status":"ok"}
active
enabled
```

Docker Compose should show the API healthy and core services up.

## Troubleshooting Pattern

Follow `systematic-debugging`: identify root cause before changing config.

Useful commands:

```bash
systemctl --user status honcho-local.service --no-pager
journalctl --user -u honcho-local.service -n 180 --no-pager
cd ~/.hermes/honcho && docker compose ps -a
cd ~/.hermes/honcho && docker compose logs --no-color --tail=160 api
cd ~/.hermes/honcho && docker compose logs --no-color --tail=160 deriver
```

## Common Pitfalls

1. **API appears unhealthy during first-run migrations.**
   Honcho may spend longer than Docker's default health window applying Alembic migrations. If Compose says `dependency failed to start: container honcho-api-1 is unhealthy`, but API logs show migrations continuing and later startup succeeds, increase the API healthcheck window rather than assuming the API is broken.

   Durable fix pattern:

   ```yaml
   healthcheck:
     test:
       [
         "CMD",
         "/app/.venv/bin/python",
         "-c",
         "import urllib.request; urllib.request.urlopen('http://localhost:8000/health', timeout=2).read()",
       ]
     interval: 5s
     timeout: 5s
     retries: 60
     start_period: 180s
   ```

2. **Port collision with normal app development.**
   Do not use port `8000` on the host for Honcho if the user regularly runs Django/FastAPI/dev servers. Bind Honcho's container port 8000 to a distinctive localhost host port such as `8473`.

3. **Assuming Docker Desktop is available in WSL.**
   Always verify `docker info`. On Windows/WSL, Docker Desktop may be installed but not running, or WSL integration may not be enabled.

4. **Claiming memory is active without Hermes verification.**
   `curl /health` only proves Honcho is alive. Also run `hermes memory status` to confirm Hermes is actually using provider `honcho`.

5. **Gateway dependency configured but systemd not reloaded.**
   After writing service/drop-in files, run `systemctl --user daemon-reload` before restarting services.

6. **Hard-coding Windows paths in WSL commands.**
   From WSL use `/mnt/c/...` paths or call the Windows executable explicitly when needed. Docker Desktop's Windows `docker.exe` path may be required depending on the environment.

## Final Response Format

When setup/fix is complete, respond with:

```text
Done.

Honcho:
- URL: http://127.0.0.1:8473
- Health: <health response>
- Service: <active/enabled>

Hermes memory:
- Provider: honcho
- Status: available

Autostart:
- honcho-local.service enabled
- gateway drop-in: Wants/After honcho-local.service

Fixes applied:
- <brief root cause + changed file>

Verification:
- <commands/results>
```

## References

- `references/honcho-healthcheck-migration-timeout.md` — first-run migration healthcheck failure and fix pattern.
