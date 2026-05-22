# Hermes Git Projects Plugin

Standalone Hermes dashboard plugin for Git-aware project management.

It lets a Hermes user:

- paste a Git repository URL and import it as a project;
- keep a managed local clone under `$HERMES_HOME/hermes-git-projects/repos/`;
- scan projects for branch/remote/dirty/ahead-behind/latest-commit/stack details;
- log an issue and automatically create a Hermes Kanban todo for resolving it;
- attach relevant skills, parent task IDs, labels, severity, assignee, and a recommended branch;
- fetch, pull, push, checkout branches, and create new branches from the dashboard;
- replace the default `/projects` dashboard route with the Git Projects experience.

## Install from Hermes Dashboard

1. Open `hermes dashboard`.
2. Go to Plugins.
3. Choose install plugin by Git repo.
4. Paste this repository URL.
5. Enable the plugin and restart/reload the dashboard if prompted.

## Install from CLI

```bash
hermes plugins install TZizh/hermes-git-projects-plugin --enable
hermes dashboard --no-open --skip-build
```

Then open `/projects` in the dashboard.

## Skill pack

This repo includes a flattened Rosalia skill pack under `skills/` (95 skills). The plugin seeds missing bundled skills into `~/.hermes/skills` when it is registered, without overwriting existing skills.

Manual install is also available:

```bash
python3 ~/.hermes/plugins/hermes-git-projects/scripts/install-skill-pack.py
# or, from a clone of this repo:
python3 scripts/install-skill-pack.py
```

To make the repo searchable as a skills tap:

```bash
hermes skills tap add TZizh/hermes-git-projects-plugin
hermes skills search github
```

Because `skills/` is flattened, `hermes skills install TZizh/hermes-git-projects-plugin/skills/<skill-name>` and normal search/install flows work better than nested category-only repos.

## Data locations

```text
$HERMES_HOME/hermes-git-projects/
├── repos/                    # managed local clones
├── issues.json               # local issue records and created todo IDs
├── suggested-skills.json     # dashboard-editable skill suggestions
└── skill-pack-install.json   # seed result marker
```

## Dashboard API

Mounted at `/api/plugins/hermes-git-projects/`:

- `GET /summary`
- `POST /import`
- `POST /projects/{project_id}/source-control`
- `POST /projects/{project_id}/issues`
- `GET /suggested-skills`
- `PUT /suggested-skills`

## Safety notes

- Repo import runs `git clone` or `git fetch` only for URLs the user enters.
- Source-control actions are constrained to fetch, fast-forward pull, push current branch, checkout, and create branch.
- Skill seeding never overwrites existing skills unless the manual installer is run with `--force`.
- No credentials, memory files, user profile files, or private project/release workflow skills are included in this repository.

## Development verification

```bash
python3 -m py_compile __init__.py dashboard/plugin_api.py scripts/install-skill-pack.py
node --check dashboard/dist/index.js
```
