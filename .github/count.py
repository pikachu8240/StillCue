"""Keeps the number of downloads when an old release is deleted: GitHub forgets a deleted release's count, so each
release's highest count is written down in docs/downloads.json, and the badge on the front page adds them up."""
import json
import os
import subprocess

repo = os.environ["GITHUB_REPOSITORY"]
out = subprocess.run(["gh", "api", f"repos/{repo}/releases?per_page=100"], capture_output=True, text=True, check=True).stdout
try:
    with open("docs/downloads.json", encoding="utf-8") as f:
        kept = json.load(f)
except (OSError, ValueError):
    kept = {}
for r in json.loads(out):
    n = sum(a["download_count"] for a in r["assets"] if a["name"].endswith(".exe"))
    kept[r["tag_name"]] = max(n, kept.get(r["tag_name"], 0))
badge = {"schemaVersion": 1, "label": "downloads", "message": str(sum(kept.values())), "color": "4fa9ad"}
for path, what in (("docs/downloads.json", kept), ("docs/downloads-badge.json", badge)):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(what, f, indent=2, sort_keys=True)
        f.write("\n")
print(badge["message"], kept)
