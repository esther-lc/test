from http.server import HTTPServer, BaseHTTPRequestHandler
 
def add(a, b):
    return a + b
 
class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        message = "Hello from Jenkins!<br>"
        message += "Addition: " + str(add(10, 20))
 
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(message.encode())
 
server = HTTPServer(("0.0.0.0", 5000), MyHandler)
 
print("Server running on port 5000")
server.serve_forever()
 
