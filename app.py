import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

APP_NAME = os.getenv("APP_NAME", "default-app")
PORT = int(os.getenv("PORT", "8080"))
LOG_DIR = os.getenv("LOG_DIR", "/app/logs")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        message = f"Hello from container! App: {APP_NAME}\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(message.encode("utf-8"))

    
        try:
            os.makedirs(LOG_DIR, exist_ok=True)
            log_path = os.path.join(LOG_DIR, "requests.log")
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(f"{datetime.now().isoformat()} - {self.path}\n")
        except OSError:
            pass

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Server running on port {PORT} ({APP_NAME})")
    server.serve_forever()