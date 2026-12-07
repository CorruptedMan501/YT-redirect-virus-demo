
#!/usr/bin/env python3

from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Config
TARGET_VIDEO = "dQw4w9WgXcQ"
redirect_enabled = True

# Sample videos
VIDEOS = {
    "1": "Z3ZAGBL6UBA",
    "2": "jNQXAC9IVRw",
    "3": "VqB1uoDTdKM"
}


class RedirectHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        global redirect_enabled

        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        if parsed.path == "/":

            status = "ON" if redirect_enabled else "OFF"

            page = f"""
            <html>
            <head><title>Redirect Demonstrator</title></head>
            <body>
                <h1>YouTube Redirect Demonstrator</h1>

                <h2>Redirect Status: {status}</h2>

                <form action="/toggle" method="POST">
                    <button type="submit">
                        Turn {"OFF" if redirect_enabled else "ON"}
                    </button>
                </form>

                <h2>Select a video:</h2>

                <p><a href="/watch?id=1">Video A</a></p>
                <p><a href="/watch?id=2">Video B</a></p>
                <p><a href="/watch?id=3">Video C</a></p>
            </body>
            </html>
            """

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(page.encode())

        elif parsed.path == "/watch":

            video_id = params.get("id", [""])[0]

            if video_id not in VIDEOS:
                self.send_error(404)
                return

            if redirect_enabled:
                destination = TARGET_VIDEO
            else:
                destination = VIDEOS[video_id]

            self.send_response(302)
            self.send_header(
                "Location",
                f"https://www.youtube.com/watch?v={destination}"
            )
            self.end_headers()

        else:
            self.send_error(404)

    def do_POST(self):
        global redirect_enabled

        if self.path == "/toggle":
            redirect_enabled = not redirect_enabled

            self.send_response(303)
            self.send_header("Location", "/")
            self.end_headers()
        else:
            self.send_error(404)


server = HTTPServer(("127.0.0.1", 8000), RedirectHandler)

print("YouTube Redirect Demonstrator")
print("Open http://127.0.0.1:8000 in your browser")
print("Press CTRL+C to stop the program")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nProgram stopped.")
    server.server_close()
