"""Serves the floor map to Home Assistant's sidebar (ingress), and shares it with dashboards.

The page talks to Home Assistant through the signed-in page it opens in, so this server only hands out files.
It answers Home Assistant's ingress gateway only.

For people who aren't admins (a wall tablet or kiosk login), whose sidebars don't show apps, it also:
- copies the map's code into /config/www/floor_map, for the Floor map card on a dashboard (code only; the same files as on GitHub), and
- keeps sensor.floor_map_devices up to date with the device list, so the map on a dashboard knows your devices.
  Every signed-in Home Assistant user can read it; nothing private goes into /config/www, which is served without a sign-in."""
import functools
import json
import os
import shutil
import socket
import threading
import time
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

OPTIONS = "/data/options.json"  # where Home Assistant keeps this app's settings
APP_SLUG = socket.gethostname().replace("-", "_")  # this app's slug, so the map can link to its Configuration tab
VERSION = os.environ.get("FM_VERSION", "dev")
WWW_OUT = "/homeassistant/www/floor_map"  # Home Assistant's config folder, mapped in by config.yaml
ALLOWED = {"172.30.32.2", "127.0.0.1"}  # Home Assistant's ingress gateway, and local checks


def load_devices():
    try:
        with open(OPTIONS) as f:
            devices = json.load(f).get("devices") or []
    except (OSError, ValueError):
        devices = []
    return [{k: v for k, v in d.items() if v not in (None, "")} for d in devices if isinstance(d, dict)]


def publish_code():
    """Copy the map's code for dashboards, and the card that shows it, stamped with this version so browsers fetch it afresh."""
    if not os.path.isdir("/homeassistant"):
        print("floor map: Home Assistant's config folder isn't mapped; dashboards won't get the map", flush=True)
        return
    tmp = WWW_OUT + ".new"
    shutil.rmtree(tmp, ignore_errors=True)
    shutil.copytree("www", tmp)
    with open("card.template.js") as f:
        card = f.read().replace("__VER__", VERSION)
    with open(os.path.join(tmp, "floor-map-card.js"), "w") as f:
        f.write(card)
    shutil.rmtree(WWW_OUT, ignore_errors=True)
    os.replace(tmp, WWW_OUT)
    print(f"floor map: dashboard copy {VERSION} written to /config/www/floor_map", flush=True)


def push_devices_forever():
    """Keep sensor.floor_map_devices current. Home Assistant forgets entities set this way when it restarts, so this repeats."""
    token = os.environ.get("SUPERVISOR_TOKEN")
    if not token:
        return
    while True:
        devices = load_devices()
        body = json.dumps({"state": str(len(devices)), "attributes": {
            "friendly_name": "Floor map devices", "icon": "mdi:floor-plan", "version": VERSION, "app": APP_SLUG, "devices": devices}}).encode()
        req = urllib.request.Request("http://supervisor/core/api/states/sensor.floor_map_devices", data=body, method="POST",
                                     headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=10).read()
            wait = 300
        except Exception as e:  # Home Assistant starting up or restarting: try again soon
            print(f"floor map: couldn't update sensor.floor_map_devices yet ({e})", flush=True)
            wait = 20
        time.sleep(wait)


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", ".mjs": "text/javascript",
                      ".woff2": "font/woff2", ".json": "application/json"}

    def do_GET(self):
        if self.client_address[0] not in ALLOWED:
            self.send_error(403)
            return
        if self.path.split("?")[0].endswith("/devices.json"):
            self.send_devices()
            return
        super().do_GET()

    def send_devices(self):
        """Your devices, from the app's Configuration tab, with empty settings left out."""
        body = json.dumps({"app": APP_SLUG, "devices": load_devices()}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")  # always checks for a newer version, so updates show at once
        super().end_headers()

    def log_message(self, *args):
        pass


try:
    publish_code()
except OSError as e:
    print(f"floor map: couldn't write the dashboard copy ({e})", flush=True)
threading.Thread(target=push_devices_forever, daemon=True).start()
ThreadingHTTPServer(("0.0.0.0", 8099), functools.partial(Handler, directory="www")).serve_forever()
