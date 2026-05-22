# Hermes Dashboard Projects: Repository Import, Source Control, and Issue Todos

Use this reference when extending the Hermes dashboard Projects page beyond passive repo scanning.

## Pattern learned

A useful Projects page should support the whole project lifecycle:

1. Import a repo URL and ensure there is a local clone.
   - Store managed clones under `Path(get_hermes_home()) / "dashboard-projects"`.
   - Accept common HTTPS and SSH git URLs.
   - If the managed clone already exists, prefer `git fetch --all --prune` rather than recloning.
   - Include the managed root in the conservative project scan roots so imported repos render immediately.

2. Render source-control readiness, not just repo identity.
   - Include branch, branches list, dirty state, origin URL, upstream, ahead/behind counts, latest commit, and GitHub links where normalizable.
   - Keep operations small and explicit: fetch, ff-only pull, push current branch, checkout existing branch, create branch.
   - Return refreshed project metadata after source-control mutations so the UI can update without a full manual refresh.

3. Issue logging should create work, not just notes.
   - On local dashboard issue save, create a Kanban todo/task to resolve the issue.
   - Set `workspace_kind="dir"` and `workspace_path` to the local repo path so agents work against the real clone.
   - Store the created task id, assignee, inferred skills, parent ids, workspace path, and recommended branch back onto the local issue record.
   - Accept optional parent Kanban task ids from the UI and pass them through to task creation.

4. Infer skills conservatively from the issue/project.
   - Always include Zeo's development workflow skill when available.
   - Add systematic debugging for bug/error/failure/regression language.
   - Add TDD for bug/feature/test/acceptance language.
   - Add GitHub PR workflow when the project has a GitHub remote.
   - Add code review for non-trivial code changes.

## Backend notes

- Keep dashboard endpoints under protected `/api/...` routes.
- Use `get_hermes_home()` for all dashboard persistence and managed clone paths.
- Use subprocess git calls with bounded timeouts and return the last useful stderr/stdout on failure.
- Do not silently create remote GitHub issues; opening a prefilled GitHub issue URL remains safer.
- For Kanban creation, prefer importing `hermes_cli.kanban_db` directly inside the helper so dashboard imports do not pay Kanban setup cost until needed.

## Frontend notes

- Add typed API methods in `web/src/lib/api.ts` for import and source-control actions.
- Keep the UI operational and dense: repo import form in the project list, source-control card in the project detail, and issue todo status in recent notes.
- Show branch/upstream/ahead/behind so the user can see whether the local copy is ready for agent work.

## Verification

Run the dashboard extension checks:

```bash
python3 -m py_compile hermes_cli/web_server.py
cd web && npx eslint src/pages/ProjectsPage.tsx src/App.tsx src/lib/api.ts --max-warnings=0
cd web && npm run build
```

If FastAPI dashboard extras are available, add TestClient smoke tests for:

- `GET /api/projects`
- `POST /api/projects/import`
- `POST /api/projects/{id}/source-control`
- `POST /api/projects/{id}/issues` and verify the issue contains todo metadata.
