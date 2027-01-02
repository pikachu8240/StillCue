#!/bin/sh
# Write the numbers down and put them on main.
set -e
git fetch -q origin main
git checkout -q -B main origin/main
python3 .github/count.py
git add docs/downloads.json docs/downloads-badge.json
if ! git diff --cached --quiet; then
  git -c user.name=github-actions -c user.email=41898282+github-actions[bot]@users.noreply.github.com commit -qm "Download count"
  git push -q origin main
fi
