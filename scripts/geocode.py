"""Geocode one reference point per area with OpenStreetMap Nominatim (1 request per second, per their usage policy).

Writes data/origins.json. The origin points already used by the published table are checked in,
so you only need this if you add or move an area.
"""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

Q = {
    "Downtown Huntsville": "Huntsville, Madison County, Alabama",
    "South Huntsville": "Grissom High School, Huntsville, Alabama",
    "Hampton Cove": "Hampton Cove, Alabama",
    "Madison": "Madison, Alabama",
    "Harvest": "Harvest, Alabama",
    "Hazel Green": "Hazel Green, Alabama",
    "Meridianville": "Meridianville, Alabama",
    "New Market": "New Market, Alabama",
    "Toney": "Toney, Alabama",
    "Brownsboro": "Brownsboro, Alabama",
    "Owens Cross Roads": "Owens Cross Roads, Alabama",
    "Athens": "Athens, Limestone County, Alabama",
    "Brier Fork Crossing": "Mill Springs Lane, Huntsville, Alabama 35811",
    "Mullins Bend": "Stonycrossing Road, Meridianville, Alabama",
    "Sydney School Estates": "Sydney School Way, Hazel Green, Alabama",
    "Cummings Research Park": "Cummings Research Park, Huntsville, Alabama",
}
out = {}
for k, q in Q.items():
    u = (
        "https://nominatim.openstreetmap.org/search?format=json&limit=1&q="
        + urllib.parse.quote(q)
    )
    r = json.load(
        urllib.request.urlopen(
            urllib.request.Request(
                u,
                headers={
                    "User-Agent": "huntsville-commute-calculator (github.com/ianninic)"
                },
            )
        )
    )
    out[k] = (
        {
            "query": q,
            "lat": float(r[0]["lat"]),
            "lon": float(r[0]["lon"]),
            "osm": r[0]["osm_type"] + "/" + str(r[0]["osm_id"]),
            "display": r[0]["display_name"],
        }
        if r
        else None
    )
    print(k, out[k] and (out[k]["lat"], out[k]["lon"], out[k]["display"][:70]))
    time.sleep(1.2)
out_path = Path(__file__).resolve().parent.parent / "data" / "origins.json"
with open(out_path, "w") as f:
    json.dump(out, f, indent=1)
