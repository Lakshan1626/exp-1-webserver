# EX01 — TCP/IP Protocol Suite Web Server

## Aim

Develop a simple web server that serves an HTML page listing protocols in the TCP/IP suite and displays the student's name and register number.

## Design steps

1. Create the HTML content for the protocol list.
2. Define the request handler and server workflow in Python.
3. Start the HTTP server at `127.0.0.1:8000`.
4. Open the page in a browser and review the protocol list.

The project follows the simple-web-server structure described in the [assignment template](https://github.com/selvasachein/simplewebserver), adapted to the TCP/IP protocol-list requirement.

## Configure and run

Python 3 is required. The server uses only Python's standard library. The default output shows **Lakshan S.** and register number **19AI414**. To use different details, set these environment variables before starting it:

```powershell
$env:STUDENT_NAME = "Your Name"
$env:REGISTER_NUMBER = "Your Register Number"
python server.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Stop the server with `Ctrl+C`.

## Output

The page groups common application, transport, internet, and link protocols in a responsive table. It displays the configured name and register number at the top.

