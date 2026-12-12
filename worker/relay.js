// Optional Cloudflare Worker that relays Ontario Northland's feeds with a CORS header,
// so the page can update live every 20 seconds. Deploy it, then open the page with
// ?relay=https://<your-worker>.workers.dev/  (or set RELAY in index.html).
const BASE = "https://ontarionorthland.tmix.se";
const ROUTES = {
  "/feed/vehicleupdates.pb": ["/gtfs-realtime/vehicleupdates.pb", 10],
  "/feed/tripupdates.pb": ["/gtfs-realtime/tripupdates.pb", 10],
  "/feed/alerts.pb": ["/gtfs-realtime/alerts.pb", 30],
  "/gtfs.zip": ["/gtfs/gtfs.zip", 6 * 3600],
};
export default {
  async fetch(req) {
    const cors = { "Access-Control-Allow-Origin": "*" };
    const hit = ROUTES[new URL(req.url).pathname];
    if (req.method !== "GET" || !hit) return new Response("not found", { status: 404, headers: cors });
    const up = await fetch(BASE + hit[0], {
      headers: { "User-Agent": "northlander-tracker relay" },
      cf: { cacheTtl: hit[1], cacheEverything: true },
    });
    const h = new Headers(cors);
    h.set("Content-Type", up.headers.get("Content-Type") || "application/octet-stream");
    h.set("Cache-Control", `public, max-age=${hit[1]}`);
    return new Response(up.body, { status: up.status, headers: h });
  },
};
