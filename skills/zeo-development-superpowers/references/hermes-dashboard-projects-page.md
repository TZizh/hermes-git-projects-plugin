# Hermes Dashboard Projects Page Pattern

Use this when Zeo asks to extend the Hermes dashboard with a new operational page/tab.

## Durable Pattern

1. Load `hermes-agent` for current Hermes conventions, but do not patch bundled/protected skills.
2. Inspect the dashboard architecture before editing:
   - backend: `hermes_cli/web_server.py` FastAPI app and protected `/api/...` endpoints
   - frontend: `web/src/App.tsx` routes/sidebar nav
   - frontend API client/types: `web/src/lib/api.ts`
   - pages: `web/src/pages/*.tsx`
   - built assets: `hermes_cli/web_dist/`
3. Add new pages as built-in dashboard routes when the feature belongs in the core dashboard, not as a plugin. Preserve existing route/nav/plugin architecture.
4. Backend API endpoints under `/api/...` are protected by the dashboard session token automatically unless explicitly added to `_PUBLIC_API_PATHS`. Keep project/issue/admin endpoints protected.
5. For local dashboard persistence, store small operator notes under `get_hermes_home()` rather than hardcoding `~/.hermes`; write atomically with a temp file and replace.
6. For project discovery, prefer conservative local git repo scanning with bounded roots/depth and skip heavy directories (`node_modules`, venvs, build outputs, caches).
7. For GitHub remotes, normalize common HTTPS and SSH remotes into repo/issues/releases/new-issue links. Keep local logging separate from GitHub submission; opening a prefilled GitHub issue URL is safer than silently creating remote issues.
8. Rebuild the frontend after TSX/API edits: `cd web && npm run build`. This updates `hermes_cli/web_dist/` for the dashboard server.

## Verification Recipe

Run from the Hermes repo root:

```bash
python3 -m py_compile hermes_cli/web_server.py
cd web && npx eslint src/pages/<NewPage>.tsx src/App.tsx src/lib/api.ts --max-warnings=0
cd web && npm run build
```

For backend API smoke tests, use the Hermes venv and FastAPI TestClient so protected endpoints can use the in-process dashboard token:

```bash
./venv/bin/python - <<'PY'
from fastapi.testclient import TestClient
import hermes_cli.web_server as ws
client = TestClient(ws.app)
headers = {ws._SESSION_HEADER_NAME: ws._SESSION_TOKEN}
r = client.get('/api/projects', headers=headers)
print(r.status_code, r.json().keys())
PY
```

## Pitfalls

- Do not run dashboard API tests without a session token; 401 is expected.
- Do not make sensitive operational endpoints public just to simplify the UI.
- Do not hardcode `/home/terre/.hermes`; use `get_hermes_home()` for profile-safe storage.
- Do not assume browser visual automation is available. If browser setup is missing, verify with build/API/route checks and state that visual verification was not performed.
- Avoid `curl | python` style verification. If parsing HTTP output, use Python `urllib` directly or save/inspect content before executing anything.
