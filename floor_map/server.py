"""Serves the floor map to Home Assistant's sidebar (ingress).

The page itself talks to Home Assistant through the signed-in sidebar it opens in,
so this server only hands out files. It answers Home Assistant's ingress gateway only."""
import functools
import json
import socket
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

OPTIONS = "/data/options.json"  # where Home Assistant keeps this app's settings
APP_SLUG = socket.gethostname().replace("-", "_")  # this app's slug, so the map can link to its Configuration tab
ALLOWED = {"172.30.32.2", "127.0.0.1"}  # Home Assistant's ingress gateway, and local checks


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
        try:
            with open(OPTIONS) as f:
                devices = json.load(f).get("devices") or []
        except (OSError, ValueError):
            devices = []
        body = json.dumps({"app": APP_SLUG, "devices": [{k: v for k, v in d.items() if v not in (None, "")} for d in devices if isinstance(d, dict)]}).encode()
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


ThreadingHTTPServer(("0.0.0.0", 8099), functools.partial(Handler, directory="www")).serve_forever()
