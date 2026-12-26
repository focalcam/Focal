"""Refresh public APK counts, excluding draft uploads and checksum files."""
import json
import os
import urllib.request
from pathlib import Path

def pages(path):
    page = 1
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/repos/focalcam/{path}?per_page=100&page={page}",
            headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]})
        with urllib.request.urlopen(req, timeout=30) as response:
            batch = json.load(response)
        yield from batch
        if len(batch) < 100:
            break
        page += 1

def total(repo, stable):
    count = 0
    for release in pages(repo + "/releases"):
        if release["draft"] or (stable and release["prerelease"]):
            continue
        assets = release["assets"]
        if len(assets) >= 100:
            assets = pages(f"{repo}/releases/{release['id']}/assets")
        for asset in assets:
            if asset["state"] == "uploaded" and asset["name"].lower().endswith(".apk"):
                count += asset["download_count"]
    return count

if __name__ == "__main__":
    data = {"stable": total("Focal", True), "testers": total("Focal-Testers", False)}
    print(data)
    Path("counts.json").write_text(json.dumps(data)+"\n", encoding="utf8")
