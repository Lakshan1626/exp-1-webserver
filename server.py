"""Serve the assignment's HTML page at http://127.0.0.1:8000."""

from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8000
PROJECT_DIR = Path(__file__).resolve().parent


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory=str(PROJECT_DIR))
    server = HTTPServer((HOST, PORT), handler)
    print(f"Serving the TCP/IP Protocol Suite page at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()

