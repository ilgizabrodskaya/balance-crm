from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os
ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','3000'))),SimpleHTTPRequestHandler).serve_forever()
