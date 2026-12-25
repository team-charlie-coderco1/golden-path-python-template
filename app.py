import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


class ServiceHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {
            "/": "Hello from the Golden Path Python service!",
            "/healthz": "healthy",
            "/readyz": "ready",
        }

        path = urlsplit(self.path).path
        status = 200 if path in routes else 404
        body = routes.get(path, "Not found").encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type", "text/plain; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    port = int(os.environ.get("PORT", "8080"))

    with ThreadingHTTPServer(
        ("0.0.0.0", port), ServiceHandler
    ) as server:
        print(f"Starting service on port {port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
