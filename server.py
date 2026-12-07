"""Serve a TCP/IP protocol reference page on localhost:8000."""

from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
import os

HOST = "127.0.0.1"
PORT = 8000
STUDENT_NAME = os.environ.get("STUDENT_NAME", "Lakshan S.")
REGISTER_NUMBER = os.environ.get("REGISTER_NUMBER", "19AI414")

PROTOCOLS = [
    ("Application", "HTTP", "Transfers web pages and API data."),
    ("Application", "HTTPS", "HTTP secured with TLS encryption."),
    ("Application", "DNS", "Looks up the IP address for a domain name."),
    ("Application", "SMTP", "Sends email between mail servers."),
    ("Application", "FTP", "Transfers files between computers."),
    ("Application", "SSH", "Provides secure remote login and command access."),
    ("Transport", "TCP", "Reliable, ordered, connection-based delivery."),
    ("Transport", "UDP", "Connectionless delivery with low overhead."),
    ("Internet", "IPv4", "Routes packets using 32-bit addresses."),
    ("Internet", "IPv6", "Routes packets using 128-bit addresses."),
    ("Internet", "ICMP", "Carries network diagnostics and error messages."),
    ("Link", "Ethernet", "Moves frames across wired local networks."),
    ("Link", "Wi-Fi (IEEE 802.11)", "Moves frames across wireless local networks."),
]


def render_page():
    rows = "\n".join(
        f"<tr><td>{escape(layer)}</td><th scope='row'>{escape(name)}</th>"
        f"<td>{escape(description)}</td></tr>"
        for layer, name, description in PROTOCOLS
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>TCP/IP Protocol Suite</title>
  <style>
    :root {{ color-scheme: light; font-family: Segoe UI, Arial, sans-serif; color: #172033; background: #f3f6fb; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; padding: 40px 18px; }}
    main {{ max-width: 960px; margin: auto; }}
    .hero, .panel {{ background: white; border: 1px solid #e2e8f0; border-radius: 18px; box-shadow: 0 12px 32px #14213d0d; }}
    .hero {{ padding: 34px; background: linear-gradient(135deg, #10264b, #174e84); color: white; }}
    .eyebrow {{ color: #b8d7ff; text-transform: uppercase; letter-spacing: .14em; font-size: .78rem; font-weight: 700; }}
    h1 {{ margin: 12px 0; font-size: clamp(2rem, 5vw, 3.2rem); }}
    .hero p {{ margin: 0; color: #dbeafe; line-height: 1.6; }}
    .student {{ margin-top: 24px; display: flex; flex-wrap: wrap; gap: 12px; }}
    .student span {{ border: 1px solid #ffffff45; border-radius: 999px; padding: 9px 14px; color: #f8fbff; }}
    .panel {{ margin-top: 22px; padding: 26px; }}
    h2 {{ margin: 0 0 8px; }}
    .hint {{ color: #64748b; margin: 0 0 20px; }}
    .table-wrap {{ overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; text-align: left; }}
    th, td {{ padding: 13px 12px; border-bottom: 1px solid #e8edf4; }}
    thead th {{ color: #475569; font-size: .82rem; text-transform: uppercase; letter-spacing: .06em; }}
    tbody tr:last-child th, tbody tr:last-child td {{ border-bottom: 0; }}
    tbody th {{ color: #155da2; }}
    footer {{ padding: 18px 4px; color: #64748b; font-size: .9rem; }}
    @media (max-width: 560px) {{ body {{ padding: 18px 12px; }} .hero, .panel {{ padding: 22px; }} th, td {{ padding: 10px 8px; }} }}
  </style>
</head>
<body>
<main>
  <header class="hero">
    <div class="eyebrow">Computer Networks · Experiment 01</div>
    <h1>TCP/IP Protocol Suite</h1>
    <p>A quick guide to common protocols and the layers where they operate.</p>
    <div class="student"><span>Name: {escape(STUDENT_NAME)}</span><span>Register No.: {escape(REGISTER_NUMBER)}</span></div>
  </header>
  <section class="panel" aria-labelledby="protocol-heading">
    <h2 id="protocol-heading">Protocol List</h2>
    <p class="hint">The TCP/IP model groups network communication into four layers.</p>
    <div class="table-wrap"><table>
      <thead><tr><th>Layer</th><th>Protocol</th><th>Purpose</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div>
  </section>
  <footer>Served locally by a Python HTTP server at 127.0.0.1:8000.</footer>
</main>
</body>
</html>"""


class ProtocolPageHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404, "Page not found")
            return
        body = render_page().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        print(f"[{self.log_date_time_string()}] {format_string % args}")


if __name__ == "__main__":
    print(f"TCP/IP Protocol Suite server: http://{HOST}:{PORT}")
    print(f"Student: {STUDENT_NAME} | Register No.: {REGISTER_NUMBER}")
    print("Press Ctrl+C to stop the server.")
    HTTPServer((HOST, PORT), ProtocolPageHandler).serve_forever()


