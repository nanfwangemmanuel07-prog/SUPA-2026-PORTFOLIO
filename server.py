"""Day 11 classroom server. Prewritten by the trainer for student use.

Runs a LOCAL read-only HTTP API, with no internet or extra packages.
Do not expose it to the public internet or use it in production.
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "products.json"
HOST = "127.0.0.1"  # Local computer only
PORT = 8000


class ShopHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Send JSON for supported addresses, or a JSON 404 response."""
        if self.path == "/products":
            # The content comes from the supplied JSON file.
            body = DATA_FILE.read_bytes()
            status = 200
        elif self.path == "/health":
            body = json.dumps({"status": "ok"}).encode("utf-8")
            status = 200
        else:
            body = json.dumps({"error": "Not found"}).encode("utf-8")
            status = 404

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    server = HTTPServer((HOST, PORT), ShopHandler)
    print(f"Local API: http://{HOST}:{PORT}/products", flush=True)
    print("Press Ctrl+C to stop the server.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
