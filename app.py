from http.server import BaseHTTPRequestHandler, HTTPServer

def message():
    return "Hello from Jenkins! Version 1"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(message().encode())

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
