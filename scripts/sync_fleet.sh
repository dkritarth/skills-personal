#!/usr/bin/env bash
# Update this machine and every SSH host given, from the pushed master branch.
# Usage: scripts/sync_fleet.sh [ssh-host ...]
set -uo pipefail
repo_url=https://github.com/dkritarth/skills-marketplace.git

python3 "$(dirname "$0")/install_machine.py" || exit 1

logs=$(mktemp -d)
trap 'rm -rf "$logs"' EXIT
update_host() {
  ssh -o BatchMode=yes -o ConnectTimeout=20 "$1" bash -s -- "$repo_url" <<'REMOTE'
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
}
for host in "$@"; do
  {
    update_host "$host" >"$logs/$host" 2>&1 ||
      { sleep 10; update_host "$host" >>"$logs/$host" 2>&1; } ||
      touch "$logs/$host.failed"
  } &
  sleep 1 # the campus gateway drops bursts of new connections
done
wait
status=0
for host in "$@"; do
  echo "== $host"
  cat "$logs/$host"
  if [ -e "$logs/$host.failed" ]; then echo "FAILED: $host"; status=1; fi
done
exit $status
