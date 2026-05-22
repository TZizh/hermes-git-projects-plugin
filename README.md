# Hermes Git Projects Plugin

Standalone Hermes dashboard plugin for Git-aware project management.

Give this repo to another Hermes user and they can install the Git Projects workflow without forking or modifying Hermes core.

Repository:

```text
https://github.com/TZizh/hermes-git-projects-plugin
```

## What this adds

This plugin replaces the default Hermes Dashboard `/projects` page with a Git-aware project-management page.

It lets a Hermes user:

- paste a Git repository URL and import it as a project;
- keep a managed local clone under `$HERMES_HOME/hermes-git-projects/repos/`;
- scan projects for branch, remote, dirty state, ahead/behind, latest commit, and detected stack files;
- log an issue and automatically create a Hermes Kanban todo for resolving it;
- attach relevant skills, parent task IDs, labels, severity, assignee, and a recommended branch;
- fetch, pull, push, checkout branches, and create new branches from the dashboard;
- seed a bundled Rosalia skill pack so a fresh Hermes instance has stronger project-management, Git, GitHub, debugging, planning, and implementation workflows immediately.

## Fast install

```bash
hermes plugins install TZizh/hermes-git-projects-plugin --enable
hermes dashboard --no-open --skip-build
```

Then open the dashboard and go to:

```text
/projects
```

The normal Projects page should now render the Git Projects experience.

## Install from Hermes Dashboard

1. Start the dashboard:

   ```bash
   hermes dashboard --no-open --skip-build
   ```

2. Open the dashboard in your browser.
3. Go to `Plugins`.
4. Choose the option to install a plugin from a Git repository.
5. Paste:

   ```text
   https://github.com/TZizh/hermes-git-projects-plugin
   ```

6. Enable the plugin.
7. Restart or reload the dashboard if Hermes asks you to.
8. Open `/projects`.

## Recommended clean test install

If you want to test safely before installing into your main Hermes profile:

```bash
hermes profile create git-projects-test
hermes -p git-projects-test plugins install TZizh/hermes-git-projects-plugin --enable
hermes -p git-projects-test dashboard --no-open --skip-build
```

Then open `/projects` in that test profile's dashboard.

## First use

### 1. Import a repo

On the `/projects` page, paste a Git repository URL such as:

```text
https://github.com/owner/repo.git
```

or, if SSH is configured:

```text
git@github.com:owner/repo.git
```

The plugin clones it locally under:

```text
$HERMES_HOME/hermes-git-projects/repos/
```

If the repo already exists there, the plugin fetches updates instead of cloning again.

### 2. Review the project card

The page scans the local copy and shows useful source-control/project state, including:

- current branch;
- remote URL;
- dirty/clean working tree;
- ahead/behind status;
- latest commit;
- detected stack/config files;
- GitHub issue/release links where available.

### 3. Log an issue

Use the issue form on a project card to create a project issue.

When the issue is saved, the plugin automatically:

- records the issue locally;
- creates a Hermes Kanban todo for the work;
- links the todo to the project workspace path;
- assigns selected or inferred skills;
- keeps parent task IDs if you provided them;
- suggests a branch name like `issue/<issue-title>`.

### 4. Work with branches/source control

From the project card you can run constrained Git actions:

- fetch;
- fast-forward pull;
- push current branch to origin;
- checkout an existing branch;
- create a new branch.

Recommended flow:

```text
Import repo -> create/log issue -> create branch -> work the Kanban todo -> push branch -> open PR
```

## Skill pack

This repo includes a flattened Rosalia skill pack under `skills/`.

Current count:

```text
95 skills
```

The bundled skills are there so a younger/fresh Hermes instance has strong project-management and software-development workflows immediately instead of having to learn them from scratch.

The plugin attempts to seed missing bundled skills into:

```text
~/.hermes/skills
```

Behavior:

- existing skills are not overwritten;
- missing bundled skills are copied in;
- the install marker is written to `$HERMES_HOME/hermes-git-projects/skill-pack-install.json`;
- start a new Hermes session or run `/reload-skills` after installing skills.

Manual skill-pack install:

```bash
python3 ~/.hermes/plugins/hermes-git-projects/scripts/install-skill-pack.py
```

From a clone of this repo:

```bash
python3 scripts/install-skill-pack.py
```

Force overwrite existing skills only if you really mean it:

```bash
python3 scripts/install-skill-pack.py --force
```

## Optional: use this repo as a skills tap

To make the bundled skills searchable/installable through Hermes Skills Hub:

```bash
hermes skills tap add TZizh/hermes-git-projects-plugin
hermes skills search github
```

Because `skills/` is flattened, direct skill install identifiers look like:

```bash
hermes skills install TZizh/hermes-git-projects-plugin/skills/github-pr-workflow
hermes skills install TZizh/hermes-git-projects-plugin/skills/systematic-debugging
hermes skills install TZizh/hermes-git-projects-plugin/skills/test-driven-development
```

## Data locations

```text
$HERMES_HOME/hermes-git-projects/
├── repos/                    # managed local clones
├── issues.json               # local issue records and created todo IDs
├── suggested-skills.json     # dashboard-editable skill suggestions
└── skill-pack-install.json   # skill seed result marker
```

Installed plugin files live at:

```text
$HERMES_HOME/plugins/hermes-git-projects/
```

## Dashboard route behavior

The plugin manifest intentionally overrides the built-in dashboard Projects route:

```json
{
  "tab": {
    "path": "/projects",
    "override": "/projects",
    "position": "after:skills"
  }
}
```

So users do not need to learn a new page path. They can just open the normal Projects page.

## Dashboard API

Mounted at:

```text
/api/plugins/hermes-git-projects/
```

Routes:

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
- Private/project-specific skills were intentionally excluded from the public package.

## Troubleshooting

### Plugin installed but `/projects` still looks unchanged

Try restarting the dashboard:

```bash
hermes dashboard --no-open --skip-build
```

or restart the gateway/dashboard process you normally use.

Also confirm the plugin is enabled:

```bash
hermes plugins list
```

### Skills are not visible yet

Start a new Hermes session or run:

```text
/reload-skills
```

You can also install the bundled skill pack manually:

```bash
python3 ~/.hermes/plugins/hermes-git-projects/scripts/install-skill-pack.py
```

### Repo import fails

Check that:

- `git` is installed;
- the repo URL is HTTPS or SSH;
- private repos are accessible from your machine;
- SSH keys or GitHub credentials are configured if needed.

### Push fails

The plugin pushes the current branch to `origin`. Make sure:

- you have permission to push to the repo;
- the remote is named `origin`;
- the current branch is not detached;
- credentials are configured for HTTPS or SSH.

## Development verification

From this repository:

```bash
python3 -m py_compile __init__.py dashboard/plugin_api.py scripts/install-skill-pack.py
node --check dashboard/dist/index.js
```

## Current status

This is an early standalone plugin package. It is meant to make the Git Projects idea easy to share and install while the workflow continues to grow.
