#!/usr/bin/env python3
"""Build the static site (site/index.html + styles.css) from data/commute-data.json and src/."""

import csv
import json
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"

data = json.loads((ROOT / "data" / "commute-data.json").read_text())

slim = {
    "gates": [
        {k: g[k] for k in ("id", "label", "hours", "group")} for g in data["gates"]
    ],
    "rows": [
        {
            "n": r["name"],
            "g": r["group"],
            "t": {k: [v["minutes"], v["miles"]] for k, v in r["to"].items()},
        }
        for r in data["rows"]
    ],
}

generated = datetime.fromisoformat(data["generated"])
data_date = f"{generated:%b} {generated.day}, {generated.year}"
# gate_hours_source reads "... (checked Oct 15, 2026)"
hours_date = data["gate_hours_source"].split("checked ")[-1].rstrip(")")

html = (ROOT / "src" / "template.html").read_text()
html = (
    html.replace("{{DATA_JSON}}", json.dumps(slim, separators=(",", ":")))
    .replace("{{APP_JS}}", (ROOT / "src" / "app.js").read_text())
    .replace("{{DATA_DATE}}", data_date)
    .replace("{{HOURS_DATE}}", hours_date)
)

OUT.mkdir(exist_ok=True)
(OUT / "index.html").write_text(html)
shutil.copy(ROOT / "src" / "styles.css", OUT / "styles.css")

# CSV export of the full table
with open(ROOT / "data" / "commute-table.csv", "w", newline="") as f:
    w = csv.writer(f)
    ids = [g["id"] for g in data["gates"]]
    w.writerow(["from", "group"] + [f"{i}_min" for i in ids] + [f"{i}_mi" for i in ids])
    for r in data["rows"]:
        w.writerow(
            [r["name"], r["group"]]
            + [r["to"][i]["minutes"] for i in ids]
            + [r["to"][i]["miles"] for i in ids]
        )
print(f"Built {OUT / 'index.html'} (data {data_date}, gate hours {hours_date})")
