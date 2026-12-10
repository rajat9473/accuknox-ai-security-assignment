
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

STUDENTS = [
    {"name": "Aarav", "score": 78},
    {"name": "Diya", "score": 91},
    {"name": "Kabir", "score": 84},
    {"name": "Meera", "score": 88},
    {"name": "Rohan", "score": 73},
    {"name": "Sana", "score": 95},
]

class StudentHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/students":
            data = json.dumps(STUDENTS).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_error(404)

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), StudentHandler)
    print("Student API running at http://127.0.0.1:8000")
    server.serve_forever()
