"""Pictures of the town farm for the drawings and the page."""
import functools, http.server, threading, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
h = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory="docs")); threading.Thread(target=h.serve_forever, daemon=True).start(); P = pathlib.Path("docs/_t.html")
P.write_text('<!DOCTYPE html><style>body{margin:0}#stage{width:100vw;height:100vh}</style><div id="stage"><p id="load"></p><p id="card" hidden></p></div><div id="modes"><button data-m="whole"></button><button data-m="open"></button></div><select id="go"></select><script>window.__shot=1</script><script src="vendor/three-147.min.js"></script><script src="vendor/OrbitControls-147.js"></script><script src="town.js"></script>')
with sync_playwright() as p:
    A = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--no-sandbox"]
    try: b = p.chromium.launch(channel="chrome", args=A)
    except Exception: b = p.chromium.launch(args=A)
    g = b.new_page(viewport=dict(width=1500, height=960)); g.on("pageerror", lambda e: print(e)); g.goto(f"http://127.0.0.1:{h.server_port}/_t.html"); g.wait_for_function("document.body.dataset.ready")
    for n, m, v in (("town", "whole", "all"), ("town-open", "open", "all"), ("town-hall", "open", "hall"), ("town-market", "whole", "market"), ("town-pipes", "svc", "plant")): g.evaluate("([m,v])=>__town(m,v)", [m, v]); g.wait_for_timeout(900); g.screenshot(path=f"/tmp/{n}.png"); Image.open(f"/tmp/{n}.png").convert("RGB").save(f"docs/img/{n}.jpg", quality=84)
    b.close()
P.unlink()
