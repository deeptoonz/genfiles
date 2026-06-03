from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

USERNAME = "admin"
PASSWORD = "123456"

class LoginHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"""
        <html>
        <body>
        <h2>Login Page</h2>
        <form method="POST" action="/login">
        Username: <input name="username"><br>
        Password: <input name="password" type="password"><br>
        <input type="submit" value="Login">
        </form>
        </body>
        </html>
        """)

    def do_POST(self):
        length = int(self.headers.get('Content-Length'))
        post_data = self.rfile.read(length)
        data = urllib.parse.parse_qs(post_data.decode())

        username = data.get("username", [""])[0]
        password = data.get("password", [""])[0]

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        if username == USERNAME and password == PASSWORD:
            self.wfile.write(b"Login successful")
        else:
            self.wfile.write(b"Login failed")

server = HTTPServer(("0.0.0.0", 8080), LoginHandler)
print("Server running on http://localhost:8080")
server.serve_forever()