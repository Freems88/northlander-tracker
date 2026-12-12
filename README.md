# Where's the Northlander?

An unofficial live map of Ontario Northland's Northlander train (Toronto to Cochrane), drawn with train icons, speed and ETA to the next station.

**Not affiliated with or endorsed by Ontario Northland.** Data courtesy of Ontario Northland's public GTFS and GTFS-realtime feeds (`ontarionorthland.tmix.se`). Check [ontarionorthland.ca](https://www.ontarionorthland.ca) before you travel.

## How it works

The operator's server doesn't send CORS headers, so a web page on another site can't read the feed directly. Instead, `.github/workflows/pages.yml` runs on a schedule (every 5 minutes, often later in practice), copies the feeds, and publishes them to GitHub Pages next to `index.html`. The page re-checks every minute.

For truly live data (every 20 seconds):

- **Locally:** `python3 serve.py`, then open http://localhost:8765
- **Relay (in use):** `RELAY` in `index.html` points at a Cloudflare Worker running `worker/relay.js` as a Cloudflare Worker, then open the page with `?relay=https://<your-worker>.workers.dev/` or set `RELAY` in `index.html`.

## Why the official tracker shows a bus

The operator's `routes.txt` files routes 90/91 (Northlander) under `route_type 3`, the GTFS code for a bus. This page picks its icon by route name instead.
