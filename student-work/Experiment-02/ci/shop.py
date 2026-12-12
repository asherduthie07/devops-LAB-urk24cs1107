import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import sys

def cart_total(catalog, item, quantity):
    if not isinstance(quantity, int) or not 1 <= quantity <= 100:
        raise ValueError("Quantity must be between 1 and 100.")
    return catalog[item] * quantity

def serve(catalog, release, port):
    class ShopHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/health":
                content_type = "application/json"
                body = json.dumps({"status": "ok", "release": release}).encode()
            elif self.path == "/cart":
                content_type = "application/json"
                body = json.dumps({"item": "Notebook", "quantity": 2,
                                   "total_inr": cart_total(catalog, "Notebook", 2)}).encode()
            elif self.path == "/":
                content_type = "text/html; charset=utf-8"
                total = cart_total(catalog, "Notebook", 2)
                body = f"""<!doctype html><html lang="en"><meta charset="utf-8">
                <title>Experiment 02 - Shopping Cart</title>
                <style>body{{font:18px system-ui;background:#f3f5f9;color:#172238;margin:7vh auto;max-width:670px;padding:20px}}
                main{{background:#fff;border:1px solid #dae1ea;border-radius:14px;padding:32px}}
                h1{{margin-top:0}} dt{{color:#42536b}} dd{{margin:0 0 13px;font-weight:650}}
                footer{{margin-top:24px;color:#42536b;font-size:14px}}</style>
                <main><h1>Shopping Cart</h1><dl><dt>Item</dt><dd>Notebook</dd>
                <dt>Quantity</dt><dd>2</dd><dt>Cart total</dt><dd>₹{total}</dd></dl>
                <footer>DevOps Experiment 02 · Local deployment · Release {release}</footer></main></html>""".encode()
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    with HTTPServer(("127.0.0.1", port), ShopHandler) as server:
        print(f"Listening at http://127.0.0.1:{server.server_port}", flush=True)
        server.serve_forever()

def main():
    catalog, release, port = sys.argv[1:]
    serve(json.loads(Path(catalog).read_text()), release, int(port))
