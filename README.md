# Where's the Northlander?

An unofficial live map of Ontario Northland's Northlander train (Toronto to Cochrane), drawn with train icons, speed and ETA to the next station. It has a dashboard view and a zoomable street map (`#map`, Leaflet with OpenStreetMap tiles, darkened with a CSS filter; Leaflet is vendored in `vendor/leaflet`, BSD-2-Clause).

**Not affiliated with or endorsed by Ontario Northland.** Data courtesy of Ontario Northland's public GTFS and GTFS-realtime feeds. Check [ontarionorthland.ca](https://www.ontarionorthland.ca) before you travel.

## Data

- Live positions: `https://ontarionorthland.tmix.se/gtfs-realtime/vehicleupdates.pb`
- Predictions: `https://ontarionorthland.tmix.se/gtfs-realtime/tripupdates.pb` (also `alerts.pb`)
- Timetable: `https://ontarionorthland.tmix.se/gtfs/gtfs.zip`

No key is needed, and no licence is published.

## How it works

The operator's server doesn't send CORS headers, so a web page on another site can't read the feed directly. The live map reads it through a small Cloudflare Worker relay (below). As a backup, `.github/workflows/pages.yml` copies the feeds and publishes them to GitHub Pages next to `index.html` once a day and on every push; the page falls back to that copy if the relay is down, so backup positions can be up to a day old.

For truly live data (every 20 seconds):

- **Locally:** `python3 serve.py`, then open http://localhost:8765
- **Relay (in use):** `RELAY` in `index.html` points at a Cloudflare Worker running `worker/relay.js`. If it fails, the page falls back to the GitHub copy. To try another relay, add `?relay=https://…/` to the page URL.
