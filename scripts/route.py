#!/usr/bin/env python3
"""Refresh drive times in data/commute-data.json using the public OSRM demo server.

Origins are rows[].origin and destinations are gates[] (lat/lon) in the same file.
Times are free-flow estimates for the car profile. Be gentle with the demo server:
one table request per run. Review the diff before committing, then run scripts/build.py.
"""

import json
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "data" / "commute-data.json"
d = json.loads(path.read_text())

coords = [(r["origin"]["lon"], r["origin"]["lat"]) for r in d["rows"]] + [
    (g["lon"], g["lat"]) for g in d["gates"]
]
n_src, n_dst = len(d["rows"]), len(d["gates"])
loc = ";".join(f"{lon},{lat}" for lon, lat in coords)
url = (
    f"https://router.project-osrm.org/table/v1/driving/{loc}"
    f"?sources={';'.join(map(str, range(n_src)))}"
    f"&destinations={';'.join(map(str, range(n_src, n_src + n_dst)))}"
    "&annotations=duration,distance"
)
req = urllib.request.Request(
    url, headers={"User-Agent": "huntsville-commute-calculator (github.com/ianninic)"}
)
res = json.load(urllib.request.urlopen(req, timeout=60))

for i, row in enumerate(d["rows"]):
    for j, g in enumerate(d["gates"]):
        row["to"][g["id"]] = {
            "minutes": round(res["durations"][i][j] / 60),
            "miles": round(res["distances"][i][j] / 1609.344, 1),
        }
d["generated"] = datetime.now().astimezone().isoformat(timespec="minutes")
d["request_url"] = url
path.write_text(json.dumps(d, indent=1) + "\n")
print("Updated", path)
