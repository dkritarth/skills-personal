#!/usr/bin/env bash
# Update this machine and every SSH host given, from the pushed master branch.
# Usage: scripts/sync_fleet.sh [ssh-host ...]
set -uo pipefail
repo_url=https://github.com/dkritarth/skills-marketplace.git

python3 "$(dirname "$0")/install_machine.py" || exit 1

failed=()
for host in "$@"; do
  echo "== $host"
  ssh -o BatchMode=yes -o ConnectTimeout=20 "$host" bash -s -- "$repo_url" <<'REMOTE' || failed+=("$host")
set -e
dir=$HOME/.claude/skills-personal
[ -d "$dir/.git" ] || git clone --quiet "$1" "$dir"
cd "$dir"
git fetch --quiet origin master
git merge --ff-only --quiet origin/master
git submodule update --init --quiet
python3 scripts/install_machine.py
git log -1 --format='at %h %s'
REMOTE
done
if ((${#failed[@]})); then echo "FAILED: ${failed[*]}"; exit 1; fi
