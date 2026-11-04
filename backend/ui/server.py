"""Local development server: the static page from ui/static plus the JSON API behind it."""

import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlparse

from backend.constants import UI_STATIC_DIR
from backend.ui.api import API_ROUTES, dispatch, to_json

HOST = "127.0.0.1"


class UiRequestHandler(BaseHTTPRequestHandler):
    """Serves the static page and answers /api/* requests."""

    # The page always loads "api.js"; locally that is the fetch-based client.
    STATIC_FILES = {
        "/": ("index.html", "text/html; charset=utf-8"),
        "/style.css": ("style.css", "text/css; charset=utf-8"),
        "/app.js": ("app.js", "application/javascript; charset=utf-8"),
        "/api.js": ("api_server.js", "application/javascript; charset=utf-8"),
    }

    # region Routing
    def do_GET(self):
        url = urlparse(self.path)
        if url.path in API_ROUTES:
            self._send_api(url.path, dict(parse_qsl(url.query)))
        elif url.path in self.STATIC_FILES:
            filename, content_type = self.STATIC_FILES[url.path]
            self._send(200, content_type, (UI_STATIC_DIR / filename).read_bytes())
        else:
            self._send_json(404, {"error": "Not found"})

    def log_message(self, format, *args):
        pass   # keep the terminal quiet
    # endregion Routing

    # region Responses
    def _send_api(self, path, params):
        try:
            status, payload = dispatch(path, params)
            self._send_json(status, payload)
        except Exception as error:   # report it to the page instead of dropping the connection
            traceback.print_exc()
            self._send_json(500, {"error": f"Server error: {error}"})

    def _send_json(self, status, payload):
        self._send(status, "application/json", to_json(payload).encode())

    def _send(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    # endregion Responses


def serve(port=8000, open_browser=True):
    server = ThreadingHTTPServer((HOST, port), UiRequestHandler)
    address = f"http://{HOST}:{port}/"
    print(f"Serving {address}  (Ctrl+C to stop)")
    if open_browser:
        webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
