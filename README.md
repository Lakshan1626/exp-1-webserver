# EX01 — TCP/IP Protocol Suite Web Server

## Aim

Develop a simple web server that serves an HTML page listing protocols in the TCP/IP suite and displays the student's name and register number.

## Design steps

1. Create the HTML content for the protocol list.
2. Start a Python HTTP server to serve the page.
3. Run the server at `127.0.0.1:8000`.
4. Open the page in a browser.

The project follows the simple-web-server structure described in the [assignment template](https://github.com/selvasachein/simplewebserver), adapted to the TCP/IP protocol-list requirement.

## Run

Python 3 is required. The server uses only Python's standard library.

```powershell
python server.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Stop the server with `Ctrl+C`.

## Output

The page displays **Lakshan S.** and register number **19AI414**, followed by common application, transport, internet, and link protocols in a responsive table. The output page is [index.html](index.html).

