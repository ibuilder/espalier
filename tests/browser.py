"""Open every page in Chrome on a desktop and a phone, load the IFC file and every sheet, and fail on any error."""
import functools, http.server, json, sys, threading, pathlib, ifcopenshell
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
h = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory="docs")); threading.Thread(target=h.serve_forever, daemon=True).start(); U = f"http://127.0.0.1:{h.server_port}/"; bad = []; shots = pathlib.Path("/tmp/shots"); shots.mkdir(exist_ok=True)
with sync_playwright() as p:
    A = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--no-sandbox"]
    try: b = p.chromium.launch(channel="chrome", args=A)
    except Exception: b = p.chromium.launch(args=A)
    for name, w, hh in (("desktop", 1280, 900), ("phone", 390, 844)):
        c = b.new_context(viewport=dict(width=w, height=hh)); g = c.new_page(); g.route("**/fonts.g*/**", lambda r: r.abort()); g.set_default_timeout(90000)
        g.on("pageerror", lambda e: bad.append(str(e))); g.on("console", lambda m: m.type == "error" and "ERR_FAILED" not in m.text and bad.append(m.text)); g.on("response", lambda r: r.status >= 400 and bad.append(f"{r.status} {r.url}"))
        wide = lambda: g.evaluate("document.documentElement.scrollWidth") > w and bad.append(f"{name} {g.url} is too wide")
        g.goto(U); g.wait_for_function("!document.getElementById('load')"); g.wait_for_timeout(1500); g.screenshot(path=shots/f"{name}-home.png"); wide()
        for v in ("open", "svc", "whole"): g.click(f"[data-m={v}]"); g.wait_for_timeout(600); g.locator("#stage").screenshot(path=shots/f"{name}-{v}.png")
        for v in "012": g.click(f"#months [data-v='{v}']")
        g.locator("#hour").fill("8"); "Sun" in g.locator("#sunsay").inner_text() or bad.append("no sun text"); g.click("#night"); g.click("#night"); g.locator("#go").select_option("L7"); g.wait_for_timeout(1500); g.locator("#stage").screenshot(path=shots/f"{name}-L7.png"); g.locator("#go").select_option("")
        for f in ("index.html", "plan.html", "guide.html"):
            g.goto(U+f); g.wait_for_timeout(500); wide(); g.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')"); g.wait_for_function("[...document.images].every(i => i.complete)"); g.evaluate("[...document.images].every(i => i.naturalWidth)") or bad.append(f"{f} picture missing"); g.screenshot(path=shots/f"{name}-{f[:-5]}.png", full_page=True)
            for a in set(g.evaluate("[...document.querySelectorAll('a')].map(a => a.getAttribute('href'))")):
                if a.startswith("#"): g.evaluate("i => !!document.getElementById(i)", a[1:]) or bad.append(f"{f} dead anchor {a}")
                elif not a.startswith("http"): g.request.get(U+a).ok or bad.append(f"{f} broken link {a}")
        g.goto(U+"crops.html"); g.wait_for_function("document.body.dataset.crops"); wide(); g.screenshot(path=shots/f"{name}-crops.png", full_page=True); ks = g.evaluate("[...document.querySelectorAll('#crop option')].map(o => o.value)")
        for q in ks:
            g.select_option("#crop", q); g.locator("#day").fill("3"); a = g.locator("#now").inner_text(); g.locator("#day").evaluate("e => { e.value = e.max; e.dispatchEvent(new Event('input')) }"); b_ = g.locator("#now").inner_text(); "cm tall" in b_ and a != b_ or bad.append(f"{q} does not grow"); "NaN" in g.locator("#side").inner_text()+b_ and bad.append(q+" NaN")
        g.click("#one"); g.click("#play"); g.wait_for_timeout(700); g.click("#play"); g.click("#p2"); "9 of 9" in g.locator("#total").inner_text() or bad.append("planner total"); g.locator("[data-k=spinach]").fill("3"); "more than nine" in g.locator("#warn").inner_text() or bad.append("planner warning")
        for a in g.evaluate("[...document.querySelectorAll('a')].map(a => a.getAttribute('href'))"): a.startswith("http") or g.request.get(U+a).ok or bad.append("crops broken link "+a)
        g.goto(U+"town.html"); g.wait_for_function("document.body.dataset.ready"); g.wait_for_timeout(700); wide(); g.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')"); g.wait_for_function("[...document.images].every(i => i.complete)"); g.screenshot(path=shots/f"{name}-town.png", full_page=True); g.click("[data-m=open]"); g.select_option("#go", "hall"); g.wait_for_timeout(1300); g.locator("#stage").screenshot(path=shots/f"{name}-town-hall.png"); g.click("[data-m=svc]")
        TB = {n: d for n, d, _ in json.load(open("docs/town-figures.json"))["cases"]}
        for gr, di, n in ((0, 20, "Base plan: town bond, no grants"), (35, 20, "Grant covers 35%"), (0, 50, "Half the greens sold direct in the shop")): g.locator("#grant").fill(str(gr)); g.locator("#direct").fill(str(di)); abs(int(g.evaluate("document.body.dataset.home"))-TB[n]["home"]) < 2 or bad.append(f"town slider {n}: {g.evaluate('document.body.dataset.home')}")
        g.locator("#direct").fill("20"); g.locator("#vol").fill("65"); g.locator("#grant").fill("0"); 440 < int(g.evaluate("document.body.dataset.home")) < 520 or bad.append("town volume slider")
        for a in g.evaluate("[...document.querySelectorAll('a')].map(a => a.getAttribute('href'))"): a.startswith("http") or g.request.get(U+a).ok or bad.append("town broken link "+a)
        g.goto(U+"models.html#espalier-crops"); g.wait_for_function("document.getElementById('say').textContent.startsWith('espalier-crops.ifc: ')", timeout=240000); g.wait_for_timeout(400); g.screenshot(path=shots/f"{name}-crops-ifc.png"); g.goto("about:blank")
        g.goto(U+"models.html"); g.wait_for_function("document.getElementById('say').textContent.startsWith('espalier-tower.ifc: ')", timeout=240000); n = int(g.evaluate("document.body.dataset.parts")); k = len(ifcopenshell.open("docs/ifc/espalier-tower.ifc").by_type("IfcElement")); n == k or bad.append(f"IFC page shows {n} of {k} parts"); g.wait_for_timeout(500); g.screenshot(path=shots/f"{name}-models.png"); wide()
        g.goto(U+"drawings.html"); L = json.load(open("docs/drawings/index.json"))
        for i, (no, _) in enumerate(L):
            g.wait_for_function(f"document.body.dataset.ready=='{no}'"); i == 14 and g.screenshot(path=shots/f"{name}-drawing.png"); wide()
            ink = g.evaluate("(()=>{const c=document.getElementById('c'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=0;i<d.length;i+=40)n+=d[i]<200;return n})()"); ink < 100 and bad.append(no+" is blank"); g.click("#b")
        c.close(); print(name, n, "parts,", len(L), "sheets")
    b.close()
print("\n".join(sorted(set(bad))) or "no errors"); sys.exit(bool(bad))
