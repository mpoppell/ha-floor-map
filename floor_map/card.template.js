/* Unit 1 floor map card: shows the 3D floor map, full height, and hands it this dashboard's Home Assistant connection.
   Use it in a panel view:  type: custom:unit1-floor-map-card */
const FM_VERSION = "__VER__";
class Unit1FloorMapCard extends HTMLElement {
  setConfig(config) { this._config = config || {}; }
  set hass(hass) {
    if (!this._frame) {
      const root = this.attachShadow({ mode: "open" });
      root.innerHTML = `<style>
        :host{display:block;height:calc(100vh - var(--header-height, 56px) - env(safe-area-inset-top, 0px));height:calc(100dvh - var(--header-height, 56px) - env(safe-area-inset-top, 0px));min-height:420px;background:#16181d}
        iframe{display:block;width:100%;height:100%;border:0;background:#16181d}</style>`;
      const f = document.createElement("iframe");
      f.title = "Unit 1 floor map"; f.allow = "fullscreen";
      const st = hass.states["sensor.floor_map_devices"], v = (st && st.attributes.version) || FM_VERSION; /* the app's current version, so browsers fetch a new map after each update */
      f.src = (this._config.url || "/local/floor_map/index.html") + "?v=" + encodeURIComponent(v);
      root.appendChild(f); this._frame = f; }
    this._frame.hass = hass; /* the map reads this; it's the same signed-in connection the dashboard uses */
    this._frame.dispatchEvent(new Event("hass")); }
  getCardSize() { return 12; }
  getGridOptions() { return { columns: "full", rows: 12 }; }
  static getStubConfig() { return {}; }
}
if (!customElements.get("unit1-floor-map-card")) customElements.define("unit1-floor-map-card", Unit1FloorMapCard);
window.customCards = window.customCards || [];
window.customCards.push({ type: "unit1-floor-map-card", name: "Unit 1 floor map", description: "The 3D night-time floor map with device rings" });
