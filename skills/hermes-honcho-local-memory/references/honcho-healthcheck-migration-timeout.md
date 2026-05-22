# Honcho Healthcheck Migration Timeout

## Session Pattern

During local Honcho setup for Hermes, Docker Compose reported:

```text
dependency failed to start: container honcho-api-1 is unhealthy
honcho-local.service: Main process exited, code=exited, status=1/FAILURE
```

The API logs were not showing an application crash. They showed Alembic migrations still running, including schema/index migrations, followed later by successful FastAPI startup and `/health` returning 200.

## Root Cause

The API healthcheck window was too short for first-run database migrations.

Problematic settings:

```yaml
retries: 5
start_period: 10s
```

With `interval: 5s`, this can mark the API unhealthy before migrations and startup finish. Dependent services such as a deriver can then fail because `depends_on: condition: service_healthy` is never satisfied in time.

## Fix Pattern

Increase the API healthcheck grace window:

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

This is not a workaround for a broken API; it reflects the real first-start migration cost.

## Verification Commands

```bash
systemctl --user reset-failed honcho-local.service || true
systemctl --user restart honcho-local.service
curl -fsS http://127.0.0.1:8473/health
systemctl --user is-active honcho-local.service
cd ~/.hermes/honcho && docker compose ps
hermes memory status
```

Healthy result should include:

```text
{"status":"ok"}
active
honcho-api-1 ... healthy
Provider: honcho
Status: available
```

## Lesson

When a Compose service is unhealthy during first boot, inspect logs before changing architecture or disabling dependencies. If logs show long migrations followed by normal startup, tune the healthcheck window and then verify all dependent services run.
