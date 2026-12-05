# Method and data notes

Drive times were calculated on **Oct 16, 2026** and gate hours were checked on **Oct 15, 2026**.

## Routing

- OSRM Table API on the public demo server (`router.project-osrm.org`), car profile, OpenStreetMap data (c) OpenStreetMap contributors, ODbL.
- Estimates are free-flow: no live or historical traffic and no gate wait. No peak-hour numbers are shown, because no free, citable peak source was used.
- Minutes are rounded to whole minutes and miles to 0.1.
- The exact request URL and the distance each point had to be snapped to a routable road are stored in `data/commute-data.json`.

## Origins (one reference point each)

Points come from OpenStreetMap Nominatim (`scripts/geocode.py`, saved in `data/origins.json`).

- Most areas use the city or place centroid.
- Madison uses Madison City Hall, South Huntsville uses Grissom High School, Hampton Cove uses Hampton Cove Center, and Downtown Huntsville uses the city-center node.
- Brier Fork Crossing is **approximate**: a point on Riverton Road, because Mill Springs Lane is not yet in OpenStreetMap.
- Mullins Bend and Sydney School Estates use their main street in OpenStreetMap.

## Destinations

- Redstone Arsenal gates 1, 3, 7, 8, 9 and 10 are OpenStreetMap `military=checkpoint` nodes. Gate 1 snapped 386 m to the nearest routable road.
- NASA Marshall is routed to Gate 9, where the NASA visitor page says approved visitors enter. That page speaks to visitors, so it does not say badged employees must use Gate 9.
- Cummings Research Park is one central point for a large park, so times vary by building.
- Other employers are single points on or near their main entrance. Employer names were chosen from the Huntsville/Madison County Chamber's [Leading Employers list (July 2026)](https://asmartplace.com/wp-content/uploads/2026/07/Leading-Employers-July-2026.pdf).
- Employers with many Huntsville sites (for example Boeing, Northrop Grumman, Leidos, SAIC, Dynetics and Lockheed) are left out on purpose, since one point would mislead.

## Gate hours

Source: [Redstone Arsenal access control page](https://home.army.mil/redstone/about/Garrison/DES/physical-security/access-control).

The official page contradicts itself on two points, so the calculator words them to avoid picking a side:

- Gate 1: one table says "5:30 a.m. to 1 p.m." and another section says "5:30 a.m. to 1:30 p.m.". The calculator says "Opens 5:30 a.m.; outbound only 1:30 to 9 p.m."
- Gate 10: one table says closed on federal holidays and another section omits it.

## Rebuilding

```bash
python3 scripts/route.py   # refresh times from OSRM (optional, one request)
python3 scripts/build.py   # regenerate site/index.html and data/commute-table.csv
```

Please keep the date line in the page honest: `build.py` reads it from the `generated` field that `route.py` updates.
