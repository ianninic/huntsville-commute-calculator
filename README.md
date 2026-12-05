# Huntsville Area Commute Calculator

[![CI](https://github.com/ianninic/huntsville-commute-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/ianninic/huntsville-commute-calculator/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Drive-time estimates from Huntsville-area neighborhoods to Redstone Arsenal gates and major North Alabama employers, built for people relocating to the Rocket City for work.

![The calculator picking a home area and a workplace](docs/screenshots/demo.gif)

**Live demo:** https://commute.hsvnewhomes.com

The same calculator runs as a public tool on [hsvnewhomes.com](https://hsvnewhomes.com/redstone-commute-calculator), the site for The Nicolaou Group at Capstone Realty.

## What it does

- Pick where you might live from 15 starting points: 12 Huntsville-area towns and 3 communities The Nicolaou Group markets.
- Pick where you will work from 20 destinations: six Redstone Arsenal gates, NASA Marshall, Cummings Research Park, hospitals, the airport, downtown, Toyota and Mazda Toyota, Polaris, Blue Origin, ULA, UAH, HudsonAlpha and Adtran.
- See the estimated drive time and distance. For Redstone and NASA, it also shows the official gate hours.
- Every page states what the numbers are and are not: free-flow driving with no traffic and no gate wait, measured from one point per place.

<p>
  <img src="docs/screenshots/desktop.png" alt="Desktop view" width="68%">
  <img src="docs/screenshots/mobile.png" alt="Phone view" width="25%">
</p>

## Tech stack

- Plain HTML, CSS and JavaScript. No framework, no runtime dependencies, no API key.
- Drive times are precomputed with the [OSRM](https://project-osrm.org) table API on OpenStreetMap data and stored in `data/commute-data.json`, so the page works offline once loaded.
- Python 3 (standard library only) to refresh the data and build the page.
- Montserrat from Google Fonts.

## Run it

```bash
git clone https://github.com/ianninic/huntsville-commute-calculator.git
cd huntsville-commute-calculator
python3 -m http.server --directory site 8000
# open http://localhost:8000
```

The built page is committed in `site/`, so you do not need to build to run it.

## Project layout

```
site/        the built page (index.html + styles.css), ready to host anywhere
src/         page template, styles and calculator script
data/        routed drive times, origin points, employer points, CSV export
scripts/     build.py (build the page), route.py (refresh times), geocode.py (look up origin points)
docs/        method notes and screenshots
```

## Refreshing the data

```bash
python3 scripts/route.py   # one request to the public OSRM demo server
python3 scripts/build.py   # regenerate site/index.html and data/commute-table.csv
```

Method, sources and known limits are in [docs/METHOD.md](docs/METHOD.md). The drive times were calculated on Oct 16, 2026 and gate hours were checked on Oct 15, 2026, and the page says so.

## Limits to know about

- No live or historical traffic. Rush hour, weather, road work and the wait at a Redstone gate can add real time.
- Each place is a single reference point, so your street and building will differ. Brier Fork Crossing is an approximate point on Riverton Road.
- Redstone gate hours change, and the official page is not consistent with itself. Check it before you count on a gate.

## Credits and license

Routing by OSRM. Map data (c) [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. Employer list from the Huntsville/Madison County Chamber of Commerce.

Code is released under the [MIT License](LICENSE).
