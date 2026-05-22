# Hermes Dashboard Git Projects Plugin Pattern

Use this reference when packaging repo-import/source-control/project-issue behavior as a reusable Hermes dashboard plugin rather than only as a built-in Projects page.

## Plugin shape

Create a bundled or user-local plugin directory:

```text
plugins/hermes-git-projects/
├── plugin.yaml
├── __init__.py
├── README.md
├── docs/
│   └── architecture.md
└── dashboard/
    ├── manifest.json
    ├── plugin_api.py
    └── dist/
        └── index.js
```

`plugin.yaml` + `__init__.py` make the plugin importable/discoverable by the Hermes plugin system. For a dashboard-only plugin, `register(ctx)` can be a no-op and the real behavior can live under `dashboard/`.

`dashboard/manifest.json` should declare:

```json
{
  "name": "hermes-git-projects",
  "label": "Git Projects",
  "description": "Import Git repos as Hermes-ready projects with local clones, issue-to-todo automation, source-control actions, and selectable suggested skills.",
  "icon": "Code",
  "version": "0.1.0",
  "tab": { "path": "/git-projects", "position": "after:skills" },
  "entry": "dist/index.js",
  "api": "plugin_api.py"
}
```

The dashboard mounts plugin APIs at:

```text
/api/plugins/<plugin-name>/...
```

The frontend bundle uses `window.__HERMES_PLUGIN_SDK__` and registers itself with:

```javascript
window.__HERMES_PLUGINS__.register('hermes-git-projects', GitProjectsPage);
```

## Storage pattern

Use `get_hermes_home()` for all plugin state so profiles remain isolated:

```text
$HERMES_HOME/hermes-git-projects/
├── repos/                    # managed local clones
├── issues.json               # local issue records + Kanban todo metadata
└── suggested-skills.json     # editable suggested-skill catalog
```

Avoid storing credentials. Delegate Git auth to the user's existing Git/SSH/GitHub CLI setup.

## Behavior to preserve

- Paste repo URL → clone/fetch into managed local copy.
- Scan project metadata: branch, branches, origin, dirty state, upstream, ahead/behind, latest commit, detected stack, GitHub links when normalizable.
- Issue save → local issue record + Kanban todo creation.
- Kanban task uses `workspace_kind="dir"` and `workspace_path=<local clone path>`.
- Store selected/inferred skills, parent task ids, recommended branch, assignee, and todo id/error back on the issue.
- Source-control actions stay explicit and non-destructive: fetch, `pull --ff-only`, push current branch, checkout branch, create branch.
- Do not silently create remote GitHub issues.

## Suggested skills catalog

Keep a default editable catalog in `suggested-skills.json`. A good conservative seed:

- `zeo-development-superpowers`
- `systematic-debugging`
- `test-driven-development`
- `requesting-code-review`
- `github-pr-workflow`
- `github-code-review`
- `github-repo-management`
- `writing-plans`
- `subagent-driven-development`

Each record should include at least:

```json
{
  "name": "systematic-debugging",
  "label": "Systematic Debugging",
  "reason": "Use for bugs, regressions, failures, and unclear root causes.",
  "default": true,
  "triggers": ["bug", "error", "failure", "regression"]
}
```

## API smoke verification

Use the Hermes venv and FastAPI TestClient. When loading plugin API modules directly, register the module in `sys.modules` before `exec_module`; this avoids Pydantic/FastAPI forward-reference errors for annotations.

```python
module_name = 'hermes_git_projects_test_api'
spec = importlib.util.spec_from_file_location(module_name, plugin_api_path)
mod = importlib.util.module_from_spec(spec)
sys.modules[module_name] = mod
spec.loader.exec_module(mod)
```

For direct plugin-router tests:

```python
app = FastAPI()
app.include_router(mod.router, prefix='/api/plugins/hermes-git-projects')
client = TestClient(app)
assert client.get('/api/plugins/hermes-git-projects/summary').status_code == 200
```

For tests through `hermes_cli.web_server`, include the dashboard session header; protected API behavior can apply to plugin routes when mounted in the full dashboard app:

```python
import hermes_cli.web_server as ws
client = TestClient(ws.app)
headers = {ws._SESSION_HEADER_NAME: ws._SESSION_TOKEN}
r = client.get('/api/plugins/hermes-git-projects/summary', headers=headers)
assert r.status_code == 200
```

## Kanban pitfall

`hermes_cli.kanban_db.create_task()` may not accept `initial_status="ready"` in the current schema. Let Kanban compute readiness by using an accepted explicit initial status such as `"running"`; with parents, `create_task()` will place the task in `todo` until dependencies are complete.

## Verification checklist

```bash
./venv/bin/python -m py_compile plugins/hermes-git-projects/dashboard/plugin_api.py plugins/hermes-git-projects/__init__.py
node --check plugins/hermes-git-projects/dashboard/dist/index.js
```

Then smoke-test:

- dashboard plugin discovery includes `hermes-git-projects`
- `GET /api/plugins/hermes-git-projects/summary` returns 200 with session header in the full dashboard app
- managed repo scan returns branch metadata
- issue creation stores the issue and creates a Kanban todo
- branch creation returns refreshed project metadata
- suggested skills can be saved and reloaded
