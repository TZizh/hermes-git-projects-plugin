#!/usr/bin/env bash
set -euo pipefail

repo_root="${1:-}"
if [[ -z "$repo_root" ]]; then
  echo "usage: $0 <repo-root>" >&2
  exit 2
fi

repo_root="$(cd "$repo_root" && pwd)"
frontend="$repo_root/frontend"
backend="$repo_root/backend"

run_step() {
  local label="$1"
  shift
  echo
  echo "==> $label"
  "$@"
}

if [[ -d "$backend" ]]; then
  if [[ -f "$backend/manage.py" ]]; then
    run_step "Backend: django check" bash -lc "cd '$backend' && python3 manage.py check"
  else
    echo "Skipping backend: manage.py not found at $backend" >&2
  fi
else
  echo "Skipping backend: directory not found at $backend" >&2
fi

if [[ -d "$frontend" ]]; then
  if [[ -f "$frontend/package.json" ]]; then
    run_step "Frontend: vite build" bash -lc "cd '$frontend' && npm run build"
  else
    echo "Skipping frontend: package.json not found at $frontend" >&2
  fi
else
  echo "Skipping frontend: directory not found at $frontend" >&2
fi
