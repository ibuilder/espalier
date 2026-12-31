"""Builds the web pages in docs/ from tools/pages, the guide, the business plan and docs/figures.json."""
import json, pathlib, re, shutil, sys, markdown, pymupdf; sys.path.insert(0, ".")
from PIL import Image
D = pathlib.Path("docs"); P = pathlib.Path("tools/pages"); REPO = "https://github.com/ibuilder/espalier"; SITE = "https://ibuilder.github.io/espalier/"
F = json.load(open(D/"figures.json")); M = F["money"]; E = F["energy"]; T = F["town"]; L = json.load(open(D/"drawings/index.json")); CASE = {n: d for n, d, _ in F["cases"]}
FONT = '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&family=Public+Sans:wght@400;700&display=swap">'
CSS = """<style>
:root{color-scheme:light dark;--g:max(16px,calc((100vw - 1200px)/2));--h:"Bricolage Grotesque","Public Sans",sans-serif;--bg:light-dark(#f5f9f4,#101a14);--ink:light-dark(#16261c,#eaf3ea);--soft:light-dark(#50665a,#a9bdae);--line:light-dark(#cddccf,#31463a);--leaf:light-dark(#3c8a45,#6cbf72);--glow:light-dark(#c2328a,#ec6fb8);--brick:light-dark(#a94f2e,#de8a66);--link:light-dark(#1d6b36,#8fd79a);--panel:light-dark(#ffffff,#18261d);--alt:light-dark(#e6f0e4,#16241b)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 "Public Sans",system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:var(--h);font-weight:700;line-height:1.1;margin:0;text-wrap:balance}h1{font-size:clamp(34px,5vw,56px)}h2{font-size:clamp(28px,3.6vw,40px);margin-bottom:14px}h3{font-size:21px}
p{margin:0 0 14px;max-width:66ch}a{color:var(--link)}.band{padding:clamp(36px,5.5vw,72px) var(--g)}.alt{background:var(--alt)}
button,select,input{font:700 16px "Public Sans",system-ui,sans-serif}button,select{min-height:44px;padding:0 15px;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:4px;cursor:pointer}button[aria-pressed=true]{background:#1f4a2c;border-color:#1f4a2c;color:#fff}input[type=range]{width:100%;height:44px;margin:0;accent-color:var(--leaf);display:block}
:focus-visible{outline:3px solid var(--glow);outline-offset:2px}
nav{display:flex;gap:0 22px;flex-wrap:wrap;padding:6px var(--g);background:#1f4a2c}nav a{min-height:44px;display:flex;align-items:center;text-decoration:none;font-weight:700;color:#fff}nav a[aria-current]{text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:6px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>"""
NAV = [("index.html", "Overview"), ("plan.html", "Business plan"), ("guide.html", "Guide"), ("crops.html", "Crops"), ("models.html", "IFC models"), ("drawings.html", "Drawings")]
def page(f, title, desc, body):
    og = f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SITE}cover.jpg"><meta property="og:url" content="{SITE}{f}">'
    nav = "<nav>"+"".join(f'<a href="{a}"'+(' aria-current="page"' if a == f else "")+f">{n}</a>" for a, n in NAV)+f'<a href="{REPO}">GitHub</a></nav>'
    (D/f).write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{title}</title>\n<meta name="description" content="{desc}">{og}\n{FONT}\n{CSS}</head><body>\n{nav}\n{body}\n</body></html>')
m = lambda v: f"${v/1e6:,.0f} million"; pc = lambda v: f"{v*100:.1f}%"; mb = lambda f: f"{(D/f).stat().st_size/1e6:.0f} MB" if (D/f).stat().st_size > 1e6 else f"{(D/f).stat().st_size/1e3:.0f} KB"
# pictures of a few sheets
SHOW = ["A-201", "A-105", "A-301", "A-101", "AG-104", "G-005", "AG-107", "A-601", "P-201", "M-202"]; SHOW = [x for x in SHOW if x in dict((q["no"], 1) if isinstance(q, dict) else (q[0], 1) for q in L)]
names = {(q["no"] if isinstance(q, dict) else q[0]): (q["title"] if isinstance(q, dict) else q[1]) for q in L}; shutil.rmtree(D/"sheets", ignore_errors=True); (D/"sheets").mkdir(); size = {}
for x in SHOW: p = pymupdf.open(D/f"drawings/{x}.pdf")[0].get_pixmap(dpi=110); I = Image.frombytes("RGB", (p.width, p.height), p.samples); size[x] = I.size; I.save(D/f"sheets/{x}.jpg", quality=82)
top = max(d["yoc"] for d in CASE.values()); WAREHOUSE = ("The same farm in a tall warehouse", M["wyoc"]); wide = max(.001, M["wyoc"], *(CASE[n]["yoc"] for n in ("Greens price 15% higher", "Almost all lettuce")))
bar = lambda n, y, c="": f'<div class="{c}"><span>{n}</span><b>{pc(y)}</b><i style="--w:{y/wide*100:.1f}%"></i></div>'
pick = ["Base plan", "Almost all lettuce", "Greens price 15% lower", "Greens price 15% higher", next(n for n in CASE if n.startswith("Yield 20% higher")), "Building costs 20% more", "Racks at Chinese prices, $800 a m²", "Gas price doubles", "Six more halls, a 216 m tower"]
bars = "".join(bar(n, CASE[n]["yoc"], "base" if n == "Base plan" else "low" if CASE[n]["yoc"] < CASE["Base plan"]["yoc"] else "") for n in pick)+bar(*WAREHOUSE)
hall1 = F["canopy"]["greens"]/8; racks = [(k, v["m2"]) for k, v in T.items() if v["crop"] not in ("tomato", "pepcuc")]; COL = ["#5fae5a", "#c4455a", "#a58a72", "#2c6b45"]; used = sum(v for _, v in racks)
hall = "".join(f'<i style="width:{v/hall1*100:.2f}%;background:{c}"></i>' for (_, v), c in zip(racks, COL)); lg = "".join(f'<li style="--c:{c}">{k}, {v:,.0f} m²</li>' for (k, v), c in zip(racks, COL))+f'<li style="--c:transparent">Left over, {hall1-used:,.0f} m²</li>'
assert .28 < used/hall1 < .37; assert .87 < F["water"]["condensate"]/F["water"]["transpired"] < .93
WT = F["water"]; PR = F["produce"]; J = F["jobs"]; k3 = lambda x: f"{round(x, -3):,.0f}"; jb = [("Farm crews", J["by"]["Farm"]), ("Growers, sales, technicians, managers", J["by"]["Farm office"]), ("Plant, repairs, security, teaching", J["by"]["Building"]), ("Store, stalls, kitchens, lab", J["by"]["Tenants"]), ("Drivers", J["by"]["Contractors"])]; jm = max(c for _, c in jb)
v = dict(my=f"{F['crops']['mix']['greens_y']:.0f}", cover=f"{M['dscr']*100:.0f}", low=m(CASE["Greens price 15% lower"]["noi"]), need=f"${M['be2']:.2f}", price=f"${M['price']:.2f}", count=len(F["crops"]["model"]), mbc=mb("ifc/espalier-crops.ifc"), gpd=k3(WT["gpd"]), plain=k3(F["water_plain"]["gpd"]), sgpd=k3(WT["sewer_gpd"]), day=k3(PR["total"]["day"]), jobs=f"{J['total']:.0f}", packs=k3(PR["total"]["packs_day"]), ratio=f"{F['labor']['ratio']:.1f}", crops="".join(f"<tr><td>{c['name']}</td><td>{k3(c['sold'])}</td><td>{round(c['people'], -2):,.0f}</td></tr>" for c in PR["crops"].values()), jobbars="".join(f'<div><span>{n}</span><b>{c:.0f}</b><i style="--w:{c/jm*100:.1f}%"></i></div>' for n, c in jb), people=f"{round(F['feeds']['Lettuce and other greens'], -4):,.0f}", noi=m(M["noi"]), sales=m(M["sales"]), t26=m(M["t26"]), best=pc(CASE["Best case: 15% grants, 5.25% loan, 82.5 kg, $7.05, $800 racks"]["irr"]), wtot=m(M["wtot"]), bars=bars, gh=f"{round(M['towngh'], -2):,.0f}", hall=hall, halllg=lg, town=m(round(M["town"], -6)), townp=f"${round(M['townp'], -1):,.0f}", kwh=f"{F['calories']['kwh_day']:.0f}", food=f"{M['foodlb']/1e6:.1f} million", chp=f"{E['chp']/E['total']*100:.0f}", abs=f"{E['absorption']/E['cooling']*100:.0f}", save=f"${(M['energyg']-M['energy'])/1e6:.1f} million", pv=f"{E['pv']/E['total']*100:.0f}", co2=f"{round(E['co2_chp'], -2):,.0f}", sheets=len(L), parts=f"{json.load(open(D/'build.json'))['elements']:,}", mbx=mb("espalier-pro-forma.xlsx"), mbp=mb("drawings/espalier-plan-set.pdf"), mbi=mb("ifc/espalier-tower.ifc"),
    shots="".join(f'<figure><a href="drawings.html#{x}"><img src="sheets/{x}.jpg" width="{size[x][0]}" height="{size[x][1]}" loading="lazy" alt="{names[x]}"></a><figcaption>{x} {names[x]}</figcaption></figure>' for x in SHOW))
body = (P/"index.html").read_text()
for k, x in v.items(): assert "{"+k+"}" in body, k; body = body.replace("{"+k+"}", str(x))
assert not re.search(r"\{[a-z0-9]+\}", re.sub(r"<style>.*?</style>", "", body, flags=re.S)); shutil.copy("art/viewer.js", D/"viewer.js")
page("index.html", "Espalier, a farm tower", "An open concept for a 151 m vertical farm over a supermarket and marketplace: 3D model, plans, pro forma and business plan.", body)
# crops page
from tools import crops as tc
CD = tc.data(); (D/"crops.json").write_text(json.dumps(CD, separators=(",", ":"))); shutil.copy("art/plants.js", D/"plants.js"); ks = sorted(CD["crops"], key=lambda k: -CD["crops"][k]["m"]["after"]/CD["crops"][k]["m"]["foot"])
mny = lambda x: ("-" if x < 0 else "")+(f"${abs(x)/1e6:.1f}M" if abs(x) >= 95e3 else f"${abs(x)/1e3:.0f}k")
def mk(c): w = c["m"]["market"]; return f"{w:,.0f} times this" if c["place"] != "hall" and w >= 1 else f"{w:,.0f} halls" if w >= 10 else f"{w:.1f} halls" if w >= .95 else "A few trays" if w < .005 else f"{max(1, round(w*100))}%"
rows = "".join(f'<tr><td><button data-c="{k}">{c["name"]}</button></td><td>{c["days"]}</td><td>{c["m"]["y"]:.0f}</td><td>{c["m"]["kwh"]/c["m"]["sold"]:.1f}</td><td>${c["price"]:.2f}</td><td>{mny(c["m"]["left"])}</td><td class="{"ok" if c["m"]["after"] >= 0 else "no"}">{mny(c["m"]["after"])}</td><td>{mk(c)}</td></tr>' for k in ks for c in [CD["crops"][k]])
MX = F["crops"]["mix"]; vc = dict(count=len(ks), rows=rows, my=f"{MX['greens_y']:.0f}", mp=f"${MX['greens_price']:.2f}", cover=f"{M['dscr']*100:.0f}", n0=m(M["noi"]), n1=m(CASE["First version of this plan: 82.5 kg, $7.05 a lb"]["noi"]), n2=m(CASE["Almost all lettuce"]["noi"]), wk=f"{CD['crops']['wheat']['m']['kwh']/CD['crops']['wheat']['m']['sold']:.0f}")
assert M["dscr"] < 1 < CASE["Almost all lettuce"]["dscr"] < 1.1
b = (P/"crops.html").read_text()
for k, x in vc.items(): assert "{"+k+"}" in b, k; b = b.replace("{"+k+"}", str(x))
page("crops.html", "Espalier crops", f"Watch {len(ks)} crops grow from seed to harvest in 3D, and see which ones pay in a vertical farm.", b)
# text pages
TX = '<style>.doc{max-width:860px;margin:0 auto;padding:32px 16px 80px}.doc h2{margin:52px 0 14px;font-size:clamp(26px,3.4vw,34px)}.doc h3{margin:32px 0 10px}.doc li{margin-bottom:7px}.doc ul,.doc ol{padding-left:22px;max-width:66ch}.wide{overflow-x:auto;margin:4px 0 20px}table{border-collapse:collapse;width:100%;font-size:15.5px}th,td{text-align:left;vertical-align:top;padding:9px 16px 9px 0;border-bottom:1px solid var(--line)}th{border-bottom:2px solid var(--ink)}thead:has(th:empty):not(:has(th:not(:empty))){display:none}td:last-child,th:last-child{padding-right:0}.doc a{overflow-wrap:anywhere}pre{overflow-x:auto;background:var(--alt);padding:16px;font-size:14px}.toc{columns:2 260px;list-style:none;padding:0!important;max-width:none!important;margin:22px 0 0}.toc a{font-weight:700;display:inline-flex;min-height:36px;align-items:center}.part{border-top:3px solid var(--leaf);margin-top:60px;padding-top:26px}.part>h2:first-child{margin-top:0;font-size:clamp(30px,4vw,42px)}</style>'
md = lambda t: markdown.markdown(t, extensions=["tables", "sane_lists", "fenced_code"]).replace("<table>", '<div class="wide"><table>').replace("</table>", "</table></div>")
page("plan.html", "Espalier business plan", "Business plan for a concept farm tower on Long Island.", TX+'<main class="doc">'+md((D/"business-plan.md").read_text())+'<p><a href="espalier-pro-forma.xlsx" download>Download the pro forma</a></p></main>')
slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-"); parts = []; toc = []; ids = {}
G = sorted((D/"guide").glob("[0-9]*.md"))
for f in G: ids[f.name] = slug(f.read_text().split("\n")[0][2:])
for f in G:
    t = f.read_text(); title = t.split("\n")[0][2:]; h = md("\n".join("#"+l if re.match(r"#+ ", l) and "```" not in l and not l.startswith("# Mod") else l for l in t.split("\n"))).replace('href="../', 'href="')
    for a, i in ids.items(): h = h.replace(f'href="{a}"', f'href="#{i}"')
    toc.append(f'<li><a href="#{slug(title)}">{title}</a></li>'); parts.append(f'<section class="part" id="{slug(title)}">{h}</section>')
page("guide.html", "Espalier guide", "Sun, crops, energy, structure, model and drawings of the Espalier farm tower.", TX+f'<main class="doc"><h1>Guide</h1><ul class="toc">{"".join(toc)}</ul>{"".join(parts)}</main>')
# viewers
SKIN = "<style>:root{--deep:var(--alt);--hot:#1f4a2c;--pale:var(--link)}h1{font-size:34px}</style>"
t = (P/"models.html").read_text(); b = t[t.index("<style>\n#bar"):]; b = b[:b.rindex("</body>")] if "</body>" in b else b
b = re.sub(r"const F=\[\[.*?\]\],", 'const F=[["espalier-tower","Tower"],["espalier-crops","Crops"]],', b, count=1).replace("#1c6472,#0d3a45 55%,#07232b", "#eef5f3,#cfe0e2 60%,#a9c3c8").replace("background:#07232bee;", "background:#fff;color:#16261c;").replace("|raft tether", "|sea").replace("Seabed datum", "Ground").replace("<h1>IFC models</h1>", "<h1>IFC models</h1>").replace("s*.55", "s*.55*Math.max(1,1.05/C.aspect)").replace("s*.38", "s*.38*Math.max(1,1.05/C.aspect)").replace("s*.62", "s*.62*Math.max(1,1.05/C.aspect)")
page("models.html", "Espalier IFC models", "Open the IFC models of the Espalier farm tower and its crops in the browser, or download them.", SKIN+b)
t = (P/"drawings.html").read_text(); b = t[t.index("<style>\nheader{"):]; b = b[:b.rindex("</body>")] if "</body>" in b else b
b = b.replace("#24454d", "var(--alt)").replace("background:#0f3d48;color:var(--ink)", "background:var(--panel);color:var(--ink)").replace("drawings/drawing-set.pdf", "drawings/espalier-plan-set.pdf").replace("Barlow,", '"Public Sans",').replace("json();let n=", "json().then(a=>a.map(([no,title])=>({no,title})));let n=")
page("drawings.html", "Espalier drawings", f"Read the {len(L)}-sheet concept plan set in the browser.", SKIN+b); print("site built,", len(L), "sheets")
