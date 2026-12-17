/* Unit 1 floor map: Home Assistant bridge.
   The map was written for Claude, which hands it a connection to Home Assistant and a small database.
   Inside Home Assistant this file stands in for both, using the dashboard's own signed-in connection:
   states come from Home Assistant as they change, buttons call its actions, and your layout is saved to your HA user. */
(() => {
  if (window.claude && window.claude.use) return;
  const SEED = null; /* positions start from the app's settings until you move something */
  const err = (code, message) => Object.assign(new Error(message || code), { code });
  function findHass() {
    try { const f = window.frameElement; if (f && f.hass) return f.hass; } catch (e) {}
    try { if (window.parent !== window) { const h = window.parent.document.querySelector("home-assistant"); if (h && h.hass) return h.hass; } } catch (e) {}
    try { if (window.top !== window) { const h = window.top.document.querySelector("home-assistant"); if (h && h.hass) return h.hass; } } catch (e) {} /* inside Stimworld, inside Home Assistant */
    return null; }
  const waitHass = (ms = 10000) => new Promise((res) => { const t0 = Date.now(); const tick = () => { const h = findHass(); if (h || Date.now() - t0 > ms) res(h); else setTimeout(tick, 250); }; tick(); });
  const rec = (id, s) => ({ entity_id: id, state: s.state, attributes: s.attributes, last_changed: s.last_changed, last_updated: s.last_updated });
  const pick = (h, ids) => { const out = {}; ids.forEach((id) => { const s = h.states[id]; if (s) out[id] = rec(id, s); }); return out; };
  const NOT_HERE = "Open this map from its Floor map dashboard in Home Assistant.";
  const mcp = {
    async callTool(server, tool, input) {
      const h = findHass() || (await waitHass(4000)); if (!h) throw err("server_not_connected", NOT_HERE);
      if (tool === "ha_get_state") {
        if (!Array.isArray(input.entity_id)) { const s = h.states[input.entity_id]; if (!s) throw err("tool_error", "Home Assistant has no " + input.entity_id); return { payload: rec(input.entity_id, s) }; }
        return { payload: { states: pick(h, input.entity_id) } }; }
      if (tool === "ha_call_service") {
        try { await h.callService(input.domain, input.service, input.data || {}, input.entity_id ? { entity_id: input.entity_id } : undefined); return { payload: { success: true } }; }
        catch (e) { throw err("tool_error", (e && (e.message || (e.error && e.error.message))) || "refused"); } }
      throw err("not_in_manifest"); },
    invalidate: async () => {},
    watchTool(server, tool, input, cb) {
      const ids = [].concat(input.entity_id || []); let seen = null, timer = 0, stop = false;
      const check = () => { if (stop) return; const h = findHass(); if (!h) return;
        const now = ids.map((id) => h.states[id]); if (seen && now.every((s, i) => s === seen[i])) return; seen = now; /* only when one of the map's devices changed */
        cb({ type: "result", result: { payload: { states: pick(h, ids) }, cache: { storedAt: Date.now() } } }); };
      waitHass().then((h) => { if (stop) return; if (!h) { cb({ type: "error", error: err("server_not_connected", NOT_HERE) }); return; }
        check(); timer = setInterval(check, 1000); try { window.frameElement && window.frameElement.addEventListener("hass", check); } catch (e) {} });
      return () => { stop = true; clearInterval(timer); }; } };
  const db = { doc(path) { const key = "unit1_floor_map_" + path.replace(/\W+/g, "_");
    return {
      async get() { const h = await waitHass(); let v = null; if (h) { try { const r = await h.callWS({ type: "frontend/get_user_data", key }); v = r && r.value; } catch (e) {} }
        if (!v && path === "layout/house") v = SEED; return { exists: !!v, data: () => v }; },
      async set(v) { const h = findHass(); if (h) await h.callWS({ type: "frontend/set_user_data", key, value: v }); },
      async delete() { const h = findHass(); if (h) await h.callWS({ type: "frontend/set_user_data", key, value: null }); } }; } };
  /* on a dashboard outside the app, the device list comes from the entity the Floor Map app keeps up to date */
  const devices = async () => { const h = await waitHass(); const st = h && h.states["sensor.floor_map_devices"]; return st && Array.isArray(st.attributes.devices) ? st.attributes.devices : null; };
  /* the app's slug, for the Edit devices link, only for admins (only they can open apps) */
  const appSlug = async () => { const h = await waitHass(); const st = h && h.states["sensor.floor_map_devices"]; return h && h.user && h.user.is_admin && st ? st.attributes.app || null : null; };
  window.claude = { use: async (cap) => (cap === "mcp" ? mcp : cap === "db" ? db : null), devices, appSlug };
})();
