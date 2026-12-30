"""Pictures of the model for the page and the readme. usage: shot.py name width height js"""
import sys, asyncio, http.server, threading, functools, pathlib, shutil
from playwright.sync_api import sync_playwright
def shots(L, page_html="_v.html"):
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory="docs"); h.log_message = lambda *a: None; s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=s.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = b.new_page(viewport=dict(width=1200, height=1200)); pg.on("console", lambda m: print("console", m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: print("error", e)); pg.goto(f"http://127.0.0.1:{s.server_port}/{page_html}"); pg.wait_for_function("window.__v", timeout=60000)
        for out, w, h_, js in L: pg.set_viewport_size(dict(width=w, height=h_)); pg.wait_for_timeout(300); pg.evaluate("()=>{"+js+"}"); pg.wait_for_timeout(1700); pg.screenshot(path=out, type="jpeg", quality=88)
        b.close()
