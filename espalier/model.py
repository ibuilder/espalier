"""Draws the building, floor by floor. Heights are measured from each finished floor; the slab hangs below it."""
import math, random
from .program import *; from .geo import *; from . import structure as st_, farm as f
LV = levels(); SIZE = {k: s for k, _, s in st_.columns()}; T = .50                        # core walls
SHAFTS = [(.6, 6.6, 2.7, 12.4), (3.6, 14, 8.4, 17.5), (5.6, 18.6, 8.4, 23.4), (51.6, 14, 56.4, 18.4), (51.6, 6.6, 54.7, 10.0), (55.6, 6.6, 59.4, 10.0), (57.4, 17.6, 59.4, 23.4)]
FARM = ("greens", "herbs", "berries", "mushrooms"); TALL = ("greens", "herbs")
def wall(x0, y0, x1, y1, t, h, holes=()):
    """Straight wall cut by openings (distance along, width, height, sill)."""
    ax = abs(x1-x0) > abs(y1-y0); L_ = abs(x1-x0)+abs(y1-y0); B = lambda a, b, z0, z1: box(x0+a, y0-t/2, z0, x0+b, y0+t/2, z1) if ax else box(x0-t/2, y0+a, z0, x0+t/2, y0+b, z1); out = []; at = 0; cols = {}
    for u, w, hh, z in sorted(holes): cols.setdefault((round(u-w/2, 3), round(u+w/2, 3)), []).append((z, z+hh))
    for (a, b), zs in sorted(cols.items()):
        if a > at+.01: out.append(B(at, a, 0, h))
        z = 0
        for p, q in sorted(zs):
            if p > z+.01: out.append(B(a, b, z, p))
            z = q
        if h > z+.01: out.append(B(a, b, z, h))
        at = b
    if L_ > at+.01: out.append(B(at, L_, 0, h))
    return out
def stair(x0, y0, x1, y1, h):
    """Switchback flights that fill a 2.1 x 5.8 m well."""
    out = []; nf = max(2, 2*round(h/5)); n = math.ceil(h/.178/nf); rise = h/(n*nf); w = (x1-x0)/2-.05; run = .28*(n-1); ya, yb = y0+1.0, y0+1.0+run
    for i in range(nf):
        z = i*n*rise; up = i % 2 == 0; xa = x0 if up else x1-w; P = []
        for k in range(n): P += [(k*.28 if up else run-k*.28, z+k*rise), (k*.28 if up else run-k*.28, z+(k+1)*rise)]
        top = P[-1]; P += [(top[0]+(.02 if up else -.02), top[1]-.25), ((0 if up else run), z-.0+.0)]
        out.append(prism([(a, b) for a, b in P], (xa+w, ya, 0), (1, 0, 0), -w, (0, 1, 0)) if False else ("ext", ("poly", tuple((round(a, 4), round(b, 4)) for a, b in P), ()), (xa, ya, 0), (1, 0, 0), w, (0, 1, 0)))
        zl = z+n*rise; yl = (yb, y1) if up else (y0, ya)
        if i < nf-1: out.append(box(x0, yl[0], zl-.2, x1, yl[1], zl))
    return out
class Tower:
    def __init__(s): s.M = Model("Espalier tower"); s.run()
    def a(s, st, cls, name, solids, tag, **k): return s.M.add(st, cls, name, solids, tag, **k)
    def pipe(s, st, name, a, b, r, tag, system, cls="IfcPipeSegment", **k):
        el = s.a(st, cls, name, tube(a, b, r) if cls == "IfcPipeSegment" else s.duct(a, b, r), tag, system=system, **k); pa, pb = s.M.port(el, a, "SINK"), s.M.port(el, b, "SOURCE"); el_ = (el, pa, pb); return el_
    def duct(s, a, b, wh):
        w, h = wh; x0, x1 = sorted((a[0], b[0])); y0, y1 = sorted((a[1], b[1])); z0, z1 = sorted((a[2], b[2])); return box(x0-(w/2 if x0 == x1 else 0), y0-(w/2 if y0 == y1 else 0) if z0 == z1 else y0-h/2, z0-(h/2 if z0 == z1 else 0), x1+(w/2 if x0 == x1 else 0), y1+(w/2 if y0 == y1 else 0) if z0 == z1 else y1+h/2, z1+(h/2 if z0 == z1 else 0))
    def link(s, *L): [s.M.join(p[2], q[1]) for p, q in zip(L, L[1:])]
    def run(s):
        s.S = {}
        for k, n, u, z, h in LV: s.S[k] = s.M.storey(f"{k} {n}", z, u)
        for k, n, u, z, h in LV: s.floor(k, n, u, z, h, s.S[k])
        s.foundation(); s.podium(); s.greenhouse(); s.site()
    # ---------------------------------------------------------------- one floor of the tower
    def floor(s, k, n, u, z, h, st):
        A = s.a; H = h-SLAB; hall = u in FARM; sz = SIZE.get(k, SIZE["B1"] if k == "B2" else .6); sz = min(sz, 1.15) if u in FARM+("nursery",) else sz
        for r in ROOMS.get(u, []):
            if u in ("market", "pack") : pass
            A(st, "IfcSpace", r[0], box(r[1]+.25, r[2]+.25, .02, r[3]-.25, r[4]-.25, H-.3), "space", Number=f"{k}-{ROOMS[u].index(r)+1:02d}", Area_m2=round((r[3]-r[1])*(r[4]-r[2]), 1))
        if k != "B2": A(st, "IfcSlab", "Tower slab, post-tensioned", poly(rectpts(0, 0, W, D), -SLAB, 0, [rectpts(*q) for q in SHAFTS]), "slab", predef="FLOOR", LiveLoad_kPa=st_.LL.get(u, 4.8), Thickness_mm=SLAB*1000)
        if k not in ("B2", "B1"):
            for x in COLX[1:4]:
                for y in (9., 21.): A(st, "IfcSlab", "Drop panel", box(-1.5, -1.5, -SLAB-.25, 1.5, 1.5, -SLAB), "slab", at=(x, y, 0), predef="USERDEFINED")
        # cores
        hh = 2.4; mid = [5.0] if u in TALL else []; DW = [(2.0, 1.2)]                          # stair, lobby and goods doors onto the hall
        s.core(st, h, H, u, mid)
        zb = 0
        top = H-(.25 if u not in ("roofplant",) else 0)
        for x in COLX:
            for y in (.6, 29.4): A(st, "IfcColumn", "Edge column", box(-.35, -.35, 0, .35, .35, H), "column", at=(x, y, 0), Size_mm=700)
        for x in (.6, 59.4):
            for y in (.6, 29.4): A(st, "IfcColumn", "Corner column", box(-.35, -.35, 0, .35, .35, H), "column", at=(x, y, 0), Size_mm=700)
        for x in COLX[1:4]:
            for y in (9., 21.): A(st, "IfcColumn", "Inner column", box(-sz/2, -sz/2, 0, sz/2, sz/2, H-.25), "column", at=(x, y, 0), Size_mm=sz*1000)
        if u in TALL:
            for x in COLX:
                for y in (.6, 29.4): A(st, "IfcBuildingElementPart", "Bracket for a future floor", [box(-.65, -.35, 4.55, -.35, .35, 4.95), box(.35, -.35, 4.55, .65, .35, 4.95)], "beam", at=(x, y, 0))
        if k in ("B1", "B2"): s.basement(k, st, h, H); s.risers(k, u, st, h); return
        if u not in ("market", "pack"): s.skin(k, u, z, h, H, st)
        s.risers(k, u, st, h)
        {"greens": s.hall, "herbs": s.hall, "berries": s.hall, "mushrooms": s.hall, "nursery": s.nursery, "mech": s.mech, "lab": s.lab, "sky": s.sky, "roofplant": s.crown}.get(u, lambda *a: None)(k, u, st, h, H)
        if u in ("nursery", "mech", "lab", "sky", "market", "pack"): s.common(k, u, st, H)
    def core(s, st, h, H, u, mid):
        A = s.a; F = "2 h"
        for side, R, X in (("West", CORE_W, 0), ("East", CORE_E, 51)):
            inner = 9 if side == "West" else 51; e = 1 if side == "West" else -1; doors = [(12-6-0.0, 1.6, 2.4, z) for z in [0]+mid]+[(20.5-6, 1.0, 2.2, 0)]; y0, y1 = CY0, CY1
            A(st, "IfcWall", f"{side} core wall, hall side", wall(inner-e*T/2, y0, inner-e*T/2, y1, T, H, doors), "core", FireRating=F, LoadBearing="yes"); A(st, "IfcWall", f"{side} core wall, outer side", wall(X+T/2 if side == "West" else X+CW-T/2, y0, X+T/2 if side == "West" else X+CW-T/2, y1, T, H), "core", FireRating=F, LoadBearing="yes")
            for y in (y0+T/2, y1-T/2): A(st, "IfcWall", f"{side} core end wall", wall(X+T, y, X+CW-T, y, T, H), "core", FireRating=F, LoadBearing="yes")
            seen = set(); P = []
            for r in R:                                                  # inner walls from room rectangles
                for a, b, c, d in ((r[1], r[2], r[1], r[4]), (r[3], r[2], r[3], r[4]), (r[1], r[2], r[3], r[2]), (r[1], r[4], r[3], r[4])):
                    if (a == c and (abs(a-X) < .01 or abs(a-X-CW) < .01)) or (b == d and (abs(b-y0) < .01 or abs(b-y1) < .01)): continue
                    P.append((a, b, c, d))
            V = {}; HZ = {}
            for a, b, c, d in P: (V if a == c else HZ).setdefault(a if a == c else b, []).append((b, d) if a == c else (a, c))
            merge = lambda L_: (lambda S: [S.append((a, b)) if not S or a > S[-1][1]+.01 else S.__setitem__(-1, (S[-1][0], max(S[-1][1], b))) for a, b in sorted(L_)] and S)([])
            W_ = []
            for x, L_ in V.items(): [W_.extend(wall(x, a+(.0 if a > y0 else T), x, b-(0 if b < y1 else T), .2, H, [(1.3 if b-a > 3 else (b-a)/2, .9, 2.1, 0)] if b-a > 1.6 else ())) for a, b in merge(L_)]
            for y, L_ in HZ.items(): [W_.extend(wall(a+(.1 if a > X else T), y, b-(.1 if b < X+CW else T), y, .2, H)) for a, b in merge(L_)]
            A(st, "IfcWall", f"{side} core inner walls", W_, "partition", FireRating=F, LoadBearing="no")
            for d in doors: A(st, "IfcDoor", "Lift lobby door" if d[1] > 1.2 and d[3] == 0 else "Blocked opening for a future floor" if d[3] else "Core door", box(inner-e*T/2-.04, y0+d[0]-d[1]/2, d[3], inner-e*T/2+.04, y0+d[0]+d[1]/2, d[3]+d[2]), "door", FireRating="90 min")
        if u != "roofplant" and st.Elevation > -9: 
            A(st, "IfcStair", "Stair A", stair(.7, 6.6, 2.7, 12.4, h), "stair", predef="HALF_TURN_STAIR"); A(st, "IfcStair", "Stair B", stair(57.4, 17.6, 59.3, 23.4, h), "stair", predef="HALF_TURN_STAIR")
        if u in ("market", "greens"): [A(st, "IfcTransportElement", n_, box(x, y, .05, x+w, y+d, 2.7), "lift", predef="ELEVATOR", Capacity_kg=c) for n_, x, y, w, d, c in (("Passenger lift 1", 3.8, 14.2, 2.0, 3.1, 1600), ("Passenger lift 2", 6.2, 14.2, 2.0, 3.1, 1600), ("Freight lift 1", 51.8, 14.2, 2.2, 4.0, 3000), ("Freight lift 2", 54.2, 14.2, 2.2, 4.0, 3000))]
    def skin(s, k, u, z, h, H, st):
        A = s.a; mods = round(h/5); glassy = u in ("lab", "sky"); rng = random.Random(k); green = ("panel", "panel2", "panel3")
        if u == "roofplant":                                              # open crown: slats that hide the plant and frame the sky
            for i in range(20): 
                for y in (0, D): A(st, "IfcMember", "Crown fin", box(-.08, -.25, 0, .08, .25, h), "panel3" if i % 2 else "panel", at=(1.5+3*i, y, 0))
            for i in range(10):
                for x in (0, W): A(st, "IfcMember", "Crown fin", box(-.25, -.08, 0, .25, .08, h), "panel3" if i % 2 else "panel", at=(x, 1.5+3*i, 0))
            A(st, "IfcBeam", "Crown ring", [box(-.2, -.2, h-.5, W+.2, .2, h), box(-.2, D-.2, h-.5, W+.2, D+.2, h), box(-.2, .2, h-.5, .2, D-.2, h), box(W-.2, .2, h-.5, W+.2, D-.2, h)], "beam"); return
        for m_ in range(mods):
            zz = m_*5.0; bot = -SLAB if m_ == 0 else 0.
            for face, cnt, fx in (("South", 20, lambda i: (3*i, 0)), ("North", 20, lambda i: (3*i, D)), ("West", 10, lambda i: (0, 3*i)), ("East", 10, lambda i: (W, 3*i))):
                sn = -1 if face in ("South", "West") else 1; ax = face in ("South", "North"); t = .22
                B = (lambda a, b, z0, z1, o0=0., o1=t: box(a, *(sorted((sn*o0, sn*o1))[:1]), z0, b, sorted((sn*o0, sn*o1))[1], z1)) if ax else (lambda a, b, z0, z1, o0=0., o1=t: box(sorted((sn*o0, sn*o1))[0], a, z0, sorted((sn*o0, sn*o1))[1], b, z1))
                for i in range(cnt):
                    o = (*fx(i), zz); corezone = (not ax and 2 <= i <= 7) or (ax and (i < 3 or i > 16)); top = 5-SLAB if m_ == mods-1 else 5.
                    if glassy and not (not ax and 2 <= i <= 7): A(st, "IfcPlate", f"{face} glass unit", B(.05, 2.95, bot, top, .02, .08), "glass", at=o, predef="CURTAIN_PANEL", U=1.4, SHGC=.37); A(st, "IfcMember", f"{face} mullion", B(-.05, .05, bot, top), "mullion", at=o, predef="MULLION"); continue
                    c = green[(i*7+round(z/5)*3+m_*3+rng.randrange(2)) % 3]
                    if u == "mech" and ax and not corezone: A(st, "IfcPlate", f"{face} louver", [B(.02, 2.98, bot+j*.42, bot+j*.42+.22, 0, .18) for j in range(int((top-bot)/.42))], "spandrel", at=o, predef="CURTAIN_PANEL"); continue
                    if corezone or u == "mech": A(st, "IfcPlate", f"{face} insulated panel", B(.02, 2.98, bot, top), c, at=o, predef="CURTAIN_PANEL", U=.18); continue
                    A(st, "IfcPlate", f"{face} insulated panel", [B(.02, 2.98, bot, 3.55), B(.02, 2.98, 4.25, top)], c, at=o, predef="CURTAIN_PANEL", U=.18); A(st, "IfcPlate", f"{face} view slot", B(.02, 2.98, 3.55, 4.25, .04, .12), "slot", at=o, predef="CURTAIN_PANEL", U=.8)
            if u in FARM+("nursery", "mech", "lab"):                       # solar awnings on the south face, 35 degrees
                c_, q = math.cos(math.radians(35)), math.sin(math.radians(35)); zt = 3.4 if not glassy else 3.4
                A(st, "IfcSolarDevice", "Solar awning", ("ext", ("poly", ((0, 0), (-1.45*c_, -1.45*q), (-1.45*c_+.03, -1.45*q-.05), (.03, -.05)), ()), (9, -.24, zz+zt), (1, 0, 0), 42.0, (0, 1, 0)), "awning", predef="SOLARPANEL", kWp=round(42*1.45*.215, 1)); A(st, "IfcMember", "Awning brackets", [box(9+3*i-.03, -1.2, zz+zt-.95, 9+3*i+.03, -.24, zz+zt-.87) for i in range(15)], "mullion")
    # ---------------------------------------------------------------- the growing halls
    def hall(s, k, u, st, h, H):
        A = s.a; tall = h > 6; n = TIERS if tall else (5 if u == "berries" else 4); p = TIER_H if tall else (.74 if u == "berries" else .92); z0 = .35; x0, x1 = (RX0, RX1); nm = f.CROPS[u]["name"]; Zt = z0+n*p
        for i, (a, b) in enumerate(ROWS):
            xs = [x0+(x1-x0)*j/8 for j in range(9)]
            A(st, "IfcFurniture", f"Growing rack {i+1}, {n} tiers", [box(x0, a, z0+t*p, x1, b, z0+t*p+.05) for t in range(n)]+[box(x-.04, y-.04, 0, x+.04, y+.04, Zt) for x in xs for y in (a+.05, b-.05)], "rack", Tiers=n, GrowingArea_m2=round((b-a)*(x1-x0)*n*.95), FullLoad_kPa=round(st_.rack_load()[0], 1))
            if u != "mushrooms": A(st, "IfcLightFixture", f"Grow lamps, rack {i+1}", [box(x0+.1, a+(b-a)*q-.05, z0+(t+1)*p-.045, x1-.1, a+(b-a)*q+.05, z0+(t+1)*p-.01) for t in range(n) for q in (.25, .75)], "lamp", predef="DIRECTIONSOURCE", system="Lighting power", Watts=round(f.lamp_w(u)*(b-a)*(x1-x0)*n*.95))
            A(st, "IfcBuildingElementProxy", f"{nm}, rack {i+1}", [box(x0+.05, a+.05, z0+t*p+.05, x1-.05, b-.05, z0+t*p+.05+min(.22, p*.45)) for t in range(n)], "crop", color={"greens": "6cbf3f", "herbs": "3f8f3a", "berries": "b8483f", "mushrooms": "d9c9ae"}[u])
        if tall:
            for i, (a, b) in enumerate(AISLES): x = 14+9*i; A(st, "IfcTransportElement", f"Tray crane {i+1}", [box(x0-.6, (a+b)/2-.06, .0, x1+.6, (a+b)/2+.06, .12), box(x-.15, (a+b)/2-.15, .12, x+.15, (a+b)/2+.15, Zt+.1), box(x+.15, (a+b)/2-.55, 2.2+i, x+1.9, (a+b)/2+.55, 2.4+i)], "crane", predef="CRANEWAY")
        # cooling walls at both ends, piped from the shaft
        lv = [.1, 2.85, 5.6] if tall else [.1]; ys = [2.0, 4.6, 7.2, 15.6, 18.2, 22.0, 24.6, 27.2]
        zc = Zt+.02 if False else (8.55 if tall else 4.28)
        for e, x in (("west", 9.25), ("east", 49.85)):
            for zz in lv:
                for y in ys:
                    if y-1.1 < 22 and y+1.1 > 19.4 and zz < 2.4 and y > 19 : pass
                    A(st, "IfcUnitaryEquipment", f"Cooling and drying unit, {e} wall", box(0, -1.04, 0, .9, 1.04, 2.4), "cooler", at=(x, y, zz), predef="AIRCONDITIONINGUNIT", system="Chilled water", Cooling_kW=30)
        sp = 9.55 if tall else 4.55; r = .055 if tall else .04; za, zb = (8.62, 8.86) if tall else (4.1, 4.2); g = 14.5
        for nme, z_, y_, xw, xe, sys_ in (("Chilled water supply", za, 8.0, 9.55, 50.2, "Chilled water"), ("Chilled water return", zb, 8.4, 9.8, 50.45, "Chilled water")):
            dz = 0 if not tall else .30 if "supply" in nme else .26; p1 = s.pipe(st, nme, (52.4, y_, z_), (xe, y_, z_), r, "chw", sys_); p2 = s.pipe(st, nme, (xe, y_, z_), (xe, 28.4, z_), r, "chw", sys_); p3 = s.pipe(st, nme, (xe, g+(0 if "supply" in nme else .35), z_+dz), (xw, g+(0 if "supply" in nme else .35), z_+dz), r, "chw", sys_); p4 = s.pipe(st, nme, (xw, 1.2, z_), (xw, 28.4, z_), r, "chw", sys_); s.link(p1, p2, p3, p4)
            if tall: [s.pipe(st, nme+" riser", (x, g+(0 if "supply" in nme else .35), z_), (x, g+(0 if "supply" in nme else .35), z_+dz), r, "chw", sys_) for x in (xw, xe)]
        # nutrient water out and back
        zn = 8.3 if tall else 4.0; q0 = s.pipe(st, "Nutrient supply", (53.6, 9.4, zn), (49.3, 9.4, zn), .04, "nutrient", "Nutrient water"); q1 = s.pipe(st, "Nutrient supply header", (49.3, 1.4, zn), (49.3, 28.6, zn), .04, "nutrient", "Nutrient water"); d1 = s.pipe(st, "Nutrient return header", (49.3, 1.4, .12), (49.3, 28.6, .12), .055, "drain", "Drain and return"); d0 = s.pipe(st, "Nutrient return", (49.3, 9.0, .12), (53.05, 9.0, .12), .055, "drain", "Drain and return"); s.link(q0, q1); s.link(d1, d0)
        for i, (a, b) in enumerate(ROWS): y = (a+b)/2; s.link(q1, s.pipe(st, f"Tray feed, rack {i+1}", (48.75, y, zn), (48.75, y, z0+.1), .02, "nutrient", "Nutrient water")); s.pipe(st, f"Feed arm, rack {i+1}", (49.3, y, zn), (48.75, y, zn), .02, "nutrient", "Nutrient water"); s.pipe(st, f"Tray drain, rack {i+1}", (48.75, y+.3, Zt), (48.75, y+.3, .2), .03, "drain", "Drain and return")
        # sprinklers
        m0 = s.pipe(st, "Sprinkler main", (53.0, 7.2, sp), (50.6, 7.2, sp), .05, "sprinkler", "Sprinklers"); m1 = s.pipe(st, "Sprinkler cross main", (50.6, 1.6, sp), (50.6, 28.4, sp), .05, "sprinkler", "Sprinklers"); s.link(m0, m1)
        for y in (1.7, 4.8, 7.3, 11.0, 13.2, 16.3, 19.2, 23.0, 25.2, 28.0):
            s.link(m1, s.pipe(st, "Sprinkler branch", (50.6, y, sp), (9.8, y, sp), .02, "sprinkler", "Sprinklers")); 
            for x in range(11, 50, 4): A(st, "IfcFireSuppressionTerminal", "Sprinkler head", cyl(0, 0, -.09, -.02, .035), "sprinkler", at=(x, y, sp), predef="SPRINKLER", system="Sprinklers")
        if tall:
            for i, (a, b) in enumerate(ROWS):
                for zz in (3*p+z0-.09, 7*p+z0-.09, 12*p+z0-.09): s.pipe(st, f"In-rack sprinkler line, rack {i+1}", (x0, (a+b)/2, zz), (x1, (a+b)/2, zz), .017, "sprinkler", "Sprinklers")
        # power, data, air
        zp = 9.12 if tall else 4.38
        for y, nme in ((7.0, "Lamp busway A"), (22.9, "Lamp busway B")): A(st, "IfcCableCarrierSegment", nme, box(9.9, y-.08, zp-.09, 52.8 if y > 20 else 50.0, y+.08, zp+.09), "power", predef="CABLETRUNKINGSEGMENT", system="Lighting power", Amps=800 if tall else 250, Volts=480)
        A(st, "IfcCableCarrierSegment", "Data and PoE tray", box(1.5, 13.05, zp-.03, 48.5, 13.35, zp+.05), "poe", predef="CABLETRAYSEGMENT", system="Data and PoE")
        for x in range(13, 48, 6):
            for y in (4.8, 13.2, 17.8, 25.2): A(st, "IfcSensor", "Climate and camera node, PoE", box(-.08, -.08, -.32, .08, .08, -.2), "poe", at=(x+.6, y, zp), predef="USERDEFINED", system="Data and PoE", Watts=15)
        zd = 9.3 if tall else 4.4; A(st, "IfcDuctSegment", "Fresh air and CO2 duct", box(9.7, 17.45, zd-.1 if tall else zd-.12, 50.0, 18.15, zd+(.12 if tall else .08)), "air", system="Fresh air and CO2", Flow_Ls=400); A(st, "IfcDuctSegment", "Fresh air and CO2 duct, from shaft", box(50.0, 10.05-.2 if False else 9.9, zd-.1 if tall else zd-.12, 50.4, 18.15, zd+(.12 if tall else .08)), "air", system="Fresh air and CO2")
        A(st, "IfcDuctSegment", "Fresh air and CO2 duct, shaft link", box(50.4, 9.9, zd-.1 if tall else zd-.12, 55.9, 10.3, zd+(.12 if tall else .08)), "air", system="Fresh air and CO2")
    def common(s, k, u, st, H):
        """Sprinklers, lights and air for the ordinary floors."""
        A = s.a; sp = H-.12
        m0 = s.pipe(st, "Sprinkler main", (53.0, 7.2, sp), (49.6, 7.2, sp), .05, "sprinkler", "Sprinklers"); m1 = s.pipe(st, "Sprinkler cross main", (49.6, 1.8, sp), (49.6, 28.2, sp), .05, "sprinkler", "Sprinklers"); s.link(m0, m1)
        for y in (2.0, 5.6, 7.3, 11.8, 15.0, 18.4, 22.8, 25.4, 28.0):
            s.link(m1, s.pipe(st, "Sprinkler branch", (49.6, y, sp), (10, y, sp), .02, "sprinkler", "Sprinklers"))
            for x in range(12, 49, 4): A(st, "IfcFireSuppressionTerminal", "Sprinkler head", cyl(0, 0, -.09, -.02, .035), "sprinkler", at=(x-.5, y, sp), predef="SPRINKLER", system="Sprinklers")
        for x in range(13, 49, 5):
            for y in (4, 12.6, 16.8, 26.6): A(st, "IfcLightFixture", "LED light, powered over data cable", box(-.6, -.12, -.12, .6, .12, -.04), "poe", at=(x, y, H-.45), predef="DIRECTIONSOURCE", system="Data and PoE", Watts=40)
        A(st, "IfcDuctSegment", "Supply air duct", box(10, 13.75, H-.8, 50.4, 14.45, H-.4), "air", system="Fresh air and CO2"); A(st, "IfcDuctSegment", "Supply air duct, shaft link", box(50.4, 9.7, H-.8, 50.9, 14.45, H-.4), "air", system="Fresh air and CO2"); A(st, "IfcDuctSegment", "Supply air duct, from shaft", box(50.9, 9.7, H-.8, 55.9, 10.1, H-.4), "air", system="Fresh air and CO2")
        for x in range(14, 50, 6): A(st, "IfcAirTerminal", "Air diffuser", box(-.3, -.3, -.1, .3, .3, 0), "air", at=(x, 14.1, H-.8), predef="DIFFUSER", system="Fresh air and CO2")
    # ---------------------------------------------------------------- special floors
    def part(s, st, u, H, extra=()):
        W_ = []
        R_ = ROOMS[u]; V = {}; Z = {}
        for r in R_:
            for a, b, c, d in ((r[1], r[2], r[1], r[4]), (r[3], r[2], r[3], r[4])):
                if 9.1 < a < 50.9: V.setdefault(a, []).append((b, d))
            for a, b, c, d in ((r[1], r[2], r[3], r[2]), (r[1], r[4], r[3], r[4])):
                if 1 < b < 29: Z.setdefault(b, []).append((a, c))
        def mg(L_):
            S = []
            for a, b in sorted(L_):
                if S and a <= S[-1][1]+.01: S[-1] = (S[-1][0], max(S[-1][1], b))
                else: S.append((a, b))
            return S
        hh = H-1.0
        for x, L_ in V.items():
            for a, b in mg(L_): W_ += wall(x, a, x, b, .15, hh, [(2.4, 1.8, 2.4, 0)]+([(b-a-3.4, 1.2, 2.2, 0)] if b-a > 9 else []))
        for y, L_ in Z.items():
            for a, b in mg(L_): W_ += wall(a+.08, y, b-.08, y, .15, hh, [(2.6, 1.8, 2.4, 0)]+([(b-a-4.4, 1.8, 2.4, 0)] if b-a > 12 else []))
        if W_: s.a(st, "IfcWall", "Partitions", W_, "partition", LoadBearing="no")
    def nursery(s, k, u, st, h, H):
        s.part(st, u, H); n = 5; p = .62
        for i in range(9):
            x = 11+3.1*i
            for a, b in ((2, 7.5), (10.5, 19.5), (22.5, 28)): s.a(st, "IfcFurniture", "Seedling rack, 5 tiers", [box(x, a, .3+t*p, x+1.4, b, .35+t*p) for t in range(n)]+[box(x+u_-.03, y-.03, 0, x+u_+.03, y+.03, .3+n*p) for u_ in (.05, 1.35) for y in (a+.05, b-.05)], "rack", Tiers=n); s.a(st, "IfcLightFixture", "Seedling lamps", [box(x+.6, a+.1, .3+(t+1)*p-.05, x+.8, b-.1, .3+(t+1)*p-.01) for t in range(n)], "lamp", system="Lighting power", predef="DIRECTIONSOURCE"); s.a(st, "IfcBuildingElementProxy", "Seedlings", [box(x+.04, a+.05, .35+t*p, x+1.36, b-.05, .43+t*p) for t in range(n)], "crop", color="9fd46a")
        s.a(st, "IfcFurniture", "Seed lab benches", [box(43, 3+2.6*i, 0, 49, 3.9+2.6*i, .9) for i in range(4)], "shelf"); s.a(st, "IfcFlowTreatmentDevice", "Tray washer", box(43, 18, 0, 48, 20.5, 2.4), "equip")
    def mech(s, k, u, st, h, H):
        A = s.a; s.part(st, u, H)
        for i in range(3): y = 2.2+4.2*i; A(st, "IfcChiller", f"{'Absorption' if i < 2 else 'Electric'} chiller {i+1}", [box(11, y, .15, 16.5, y+1.6, 2.5), tube((11, y+2.3, 1.0), (16.5, y+2.3, 1.0), .55)], "chw", predef="HEATRECOVERY" if i < 2 else "WATERCOOLED", system="Chilled water", Tons=800)
        for i in range(6): A(st, "IfcPump", f"Pump {i+1}", [box(20+1.6*i, 3, 0, 20.8+1.6*i, 4.6, .3), tube((20.4+1.6*i, 3.2, .7), (20.4+1.6*i, 4.4, .7), .35)], "equip", system="Chilled water")
        for nm, x, y2, xe in (("Condenser water supply", 56.05, 5.2, 17.4), ("Condenser water return", 56.85, 4.4, 18.3)): s.link(s.pipe(st, nm+" branch", (x, 7.3, 3.9), (x, y2, 3.9), .2, "cond", "Condenser water"), s.pipe(st, nm+" main", (x, y2, 3.9), (xe, y2, 3.9), .2, "cond", "Condenser water"), s.pipe(st, nm+" drop to chillers", (xe, y2, 3.9), (xe, y2, 1.0), .2, "cond", "Condenser water"))
        A(st, "IfcHeatExchanger", "Plate heat exchangers", [box(20+2.5*i, 9.9, .1, 21.2+2.5*i, 12.6, 2.2) for i in range(3)], "equip", system="Heat")
        for i in range(2): A(st, "IfcUnitaryEquipment", f"Fresh air unit {i+1}, heat and moisture recovery", box(11, 16+6.5*i, .1, 22, 19.6+6.5*i, 2.9), "air", predef="AIRHANDLER", system="Fresh air and CO2", Flow_Ls=2500)
        for i in range(4): A(st, "IfcTank", f"Nutrient tank {i+1}", cyl(33+4.2*i, 4.2, 0, 3.0, 1.5), "nutrient", system="Nutrient water", Volume_L=20000)
        A(st, "IfcFlowTreatmentDevice", "UV and filter skids", [box(32+4*i, 9.9, .1, 34.4+4*i, 12.6, 1.9) for i in range(4)], "equip", system="Nutrient water")
        for i in range(2): A(st, "IfcTransformer", f"Lamp transformer {i+1}, 2,500 kVA", box(32+4.5*i, 23.4, 0, 35+4.5*i, 26.4, 2.7), "elec", system="Lighting power")
        A(st, "IfcElectricDistributionBoard", "Lamp switchboard, 480 V", box(31, 16.2, 0, 44, 17.4, 2.4), "elec", predef="SWITCHBOARD", system="Lighting power"); A(st, "IfcElectricDistributionBoard", "PoE switch racks", [box(46+.0, 22.4+1.5*i, 0, 47, 23.4+1.5*i, 2.2) for i in range(4)], "poe", predef="DISTRIBUTIONBOARD", system="Data and PoE")
        A(st, "IfcWall", "Stiffening walls to the outer columns", [q for y in (15.0,) for q in ()] or [box(9.02, .95, 0, 9.4, 5.9, H-.02), box(9.02, 24.1, 0, 9.4, 29.05, H-.02), box(50.6, .95, 0, 50.98, 5.9, H-.02), box(50.6, 24.1, 0, 50.98, 29.05, H-.02)], "core", LoadBearing="yes", FireRating="2 h")
    def lab(s, k, u, st, h, H):
        s.part(st, u, H); s.a(st, "IfcFurniture", "Lab benches", [box(x, y, 0, x+4.5, y+1.4, .92) for x in (12, 19, 33, 42) for y in (2.4, 5.6, 19.2, 24.4)], "shelf")
    def sky(s, k, u, st, h, H):
        A = s.a; s.part(st, u, 5.6); A(st, "IfcFurniture", "Tables", [cyl(12+3.4*i, 3+3.6*j, 0, .75, .5) for i in range(7) for j in range(4) if not (i == 2 and j == 2)], "shelf"); A(st, "IfcFurniture", "Kitchen line", [box(12, 19.4, 0, 27, 20.4, .95), box(12, 24, 0, 27, 25.2, .95)], "equip"); A(st, "IfcFurniture", "Lookout benches", [box(39+3.6*i, 3.2, 0, 41+3.6*i, 3.7, .45) for i in range(3)], "shelf")
        for i, (x, y) in enumerate(((38, 9), (44, 12), (48, 6), (39, 24), (45, 26), (34.5, 4), (25, 14.5), (14, 14.8))): A(st, "IfcGeographicElement", "Tree in a planter", [blob(x, y, 5.0, 1.5, 1.5), *[("mesh",)+as_mesh_box(x-.09, y-.09, .5, x+.09, y+.09, 3.8)], ("mesh",)+as_mesh_box(x-.8, y-.8, 0, x+.8, y+.8, .55)], "tree")
        A(st, "IfcGeographicElement", "Trained pear trees, espalier wall", [("mesh",)+as_mesh_box(37+.9*i, 28.3, .3, 37.07+.9*i, 28.4, 4.6) for i in range(14)]+[("mesh",)+as_mesh_box(36.8, 28.25, .9+.8*j, 49.4, 28.42, 1.12+.8*j) for j in range(5)], "vine")
    def crown(s, k, u, st, h, H):
        A = s.a
        for j, y0 in enumerate((2.0, 16.5)):
            for i, x0 in enumerate((9.4, 12.7, 16.0, 19.95, 23.25, 26.55)): A(st, "IfcCoolingTower", f"Hybrid cooler {j*6+i+1}", [box(0, 0, .5, 3.0, 11.0, 3.8)]+[cyl(1.5, 1.5+2.0*q, 3.8, 4.3, .8) for q in range(5)]+[box(u_, v_, 0, u_+.2, v_+.2, .5) for u_ in (0, 2.8) for v_ in (0, 10.8)], "tower", at=(x0, y0, 0), predef="MECHANICALINDUCEDDRAFT", system="Condenser water", Heat_kW=1700, Mode="Dry below 5 C, wet above 22 C, both between")
        P = s.pipe
        for nm, x, y1, y2, xn, yh, zr in (("Condenser water supply", 56.05, 7.3, 5.2, 31.2, 15.2, 6.6), ("Condenser water return", 56.85, 7.3, 4.4, 31.2, 14.2, 5.9)):
            s.link(P(st, nm+" riser top", (x, y1, 0), (x, y1, zr), .25, "cond", "Condenser water"), P(st, nm+" over the roof", (x, y1, zr), (x, y2, zr), .25, "cond", "Condenser water"), P(st, nm+" over the roof, west", (x, y2, zr), (xn, y2, zr), .25, "cond", "Condenser water"), P(st, nm+" to the coolers", (xn, y2, zr), (xn, yh, zr), .25, "cond", "Condenser water"), P(st, nm+" drop", (xn, yh, zr), (xn, yh, 1.1), .25, "cond", "Condenser water"), P(st, nm+" header between the coolers", (xn, yh, 1.1), (9.9, yh, 1.1), .25, "cond", "Condenser water"))
        A(st, "IfcFan", "Exhaust fans", [box(32, 3+5*i, 0, 36, 6+5*i, 2.4) for i in range(4)], "equip", system="Exhaust"); A(st, "IfcTank", "House and fire tank", box(43, 17, .8, 50, 26, 4.4), "tank", system="Water", Volume_L=200000); A(st, "IfcSolarDevice", "Roof solar, clear of the coolers", [box(31.0, 1+4.8*i, 8.6, 50.5, 4.6+4.8*i, 8.68) for i in range(6)], "canopy", predef="SOLARPANEL"); A(st, "IfcMember", "Solar frame", [box(x-.12, y-.12, 0, x+.12, y+.12, 8.6) for x in (31.5, 50) for y in (1, 15.9, 29)], "column"); A(st, "IfcTransportElement", "Lift machines", [box(3.5, 14, .2, 8.5, 17.4, 2.0), box(51.5, 14, .2, 56.5, 18, 2.0)], "lift", predef="ELEVATOR")
    def risers(s, k, u, st, h):
        A = s.a; zt = h; low = k == "B2"
        for nm, x, y, r, tag, sy in (("Chilled water supply riser", 52.4, 8.0, .15, "chw", "Chilled water"), ("Chilled water return riser", 52.4, 8.4+.0, .0, "chw", ""), ("Nutrient supply riser", 53.6, 9.4, .06, "nutrient", "Nutrient water"), ("Nutrient return riser", 53.2, 9.4+.0, .0, "drain", ""), ("Sprinkler and standpipe riser", 53.0, 7.2, .08, "sprinkler", "Sprinklers"), ("Water riser", 54.2, 7.4, .05, "fresh", "Water"), ("Condensate return riser", 54.2, 8.6, .06, "tank", "Water")):
            if r: s.pipe(st, nm, (x, y, 0), (x, y, zt), r, tag, sy)
        s.pipe(st, "Chilled water return riser", (52.0, 8.75, 0), (52.0, 8.75, zt), .15, "chw", "Chilled water"); s.pipe(st, "Nutrient return riser", (53.05, 9.0, 0), (53.05, 9.0, zt), .08, "drain", "Drain and return")
        s.pipe(st, "Cooler make-up riser, not drinking water", (54.35, 9.6, 0), (54.35, 9.6, zt if k != "L29" else 1.0), .05, "tank", "Condenser water")
        if not low and k not in ("B1", "L1", "L2", "L3", "L29"): [s.pipe(st, n_+" riser", (x_, 7.3, 0), (x_, 7.3, zt), .25, "cond", "Condenser water") for n_, x_ in (("Condenser water supply", 56.05), ("Condenser water return", 56.85))]
        s.pipe(st, "Sanitary and vent stack", (7.0, 21, 0), (7.0, 21, zt), .08, "drain", "Drain and return")
        if not low: A(st, "IfcDuctSegment", "Fresh air riser", box(55.7, 8.9, 0, 57.3, 9.95, zt), "air", system="Fresh air and CO2"); A(st, "IfcDuctSegment", "Engine flue", cyl(58.4, 7.7, 0, zt, .75), "flue", system="Exhaust")
        A(st, "IfcCableCarrierSegment", "Lamp power riser", box(52.8, 21.5, 0, 53.8, 22.1, zt), "power", predef="CABLETRUNKINGSEGMENT", system="Lighting power", Volts=13200); A(st, "IfcCableCarrierSegment", "Data riser", box(.8, 15.4, 0, 1.2, 16.0, zt), "poe", predef="CABLETRAYSEGMENT", system="Data and PoE")
    # ---------------------------------------------------------------- below ground and the podium
    def basement(s, k, st, h, H):
        A = s.a; A(st, "IfcWall", "Basement wall", poly(rectpts(-.5, -.5, W+.5, D+.5), 0, h-.36, [rectpts(0, 0, W, D)]), "core", LoadBearing="yes")
        if k == "B2":
            for n_, x, y, tag, v in (("Rain tank", 10.5, 2, "tank", 700), ("Irrigation tank", 32, 2, "nutrient", 700), ("Fire tank", 10.5, 23, "sprinkler", 380), ("Condensate tank", 32, 23, "tank", 380)): A(st, "IfcTank", n_, box(x, y, .1, x+16.5, y+(5.2 if v > 400 else 5), 4.0), tag, Volume_m3=v)
        else:
            for i in range(6): A(st, "IfcTank", f"Fish tank {i+1}", cyl(12+5.5*(i % 3), 17.4+7.8*(i//3), 0, 1.5, 1.8), "fish", Volume_m3=14)
            A(st, "IfcFurniture", "Cold store racking", [box(11+3*i, 2, z, 12.2+3*i, 7.5, z+.08) for i in range(6) for z in (.3, 1.7, 3.1)], "rack"); A(st, "IfcFlowTreatmentDevice", "Reverse osmosis and disinfection", [box(32+4*i, 3, .1, 35+4*i, 6.6, 2.2) for i in range(4)], "equip", system="Water"); A(st, "IfcPump", "Fire pump", [box(32, 23, 0, 36, 25, 1.4)], "sprinkler", system="Sprinklers"); A(st, "IfcPump", "House pumps", [box(39+2.2*i, 23, 0, 40.4+2.2*i, 25, 1.3) for i in range(4)], "equip", system="Water"); s.part(st, "b1", H)
    def foundation(s): s.a(s.S["B2"], "IfcFooting", "Mat foundation", box(-3, -4, -2.8, W+3, D+4, 0), "mat", predef="PAD_FOOTING", Concrete_m3=round((W+6)*(D+8)*2.8))
    def podium(s):
        A = s.a; L1, L2 = s.S["L1"], s.S["L2"]; out = [(PX0, PY0), (PX1, PY0), (PX1, PY1), (W, PY1), (W, 0), (0, 0), (0, PY1), (PX0, PY1)]
        A(L1, "IfcSlab", "Podium ground slab", poly(out, -.2, 0), "slab", predef="BASESLAB"); A(L2, "IfcSlab", "Podium second floor", [poly([(PX0, PY0), (PX1, PY0), (PX1, 0), (PX0, 0)], -SLAB, 0, [rectpts(56, -22, 64, -14)]), box(PX0, 0, -SLAB, 0, PY1, 0)], "slab", predef="FLOOR"); L3 = s.S["L3"]
        A(L3, "IfcSlab", "Podium roof", poly(out, -SLAB, 0), "slab", predef="ROOF"); A(L3, "IfcCovering", "Roof garden soil and planting", [box(PX0+.6, 1.2, 0, -.6, PY1-1, .35), box(W+.6, 1.2, 0, PX1-1, PY1-1, .35)], "bed", predef="ROOFING")
        A(L3, "IfcRailing", "Roof parapet", [box(PX0, PY0, 0, PX1, PY0+.25, 1.1), box(PX0, PY0+.25, 0, PX0+.25, PY1, 1.1), box(PX1-.25, PY0+.25, 0, PX1, PY1, 1.1)], "brick")
        for st, H in ((L1, 6-SLAB), (L2, 5-SLAB)):
            for x in (-17.4, -6, 6, 18, 30, 42, 54, 66, 77.4):
                for y in (-35.4, -24, -12): A(st, "IfcColumn", "Podium column", box(-.3, -.3, 0, .3, .3, H), "column", at=(x, y, 0), Size_mm=600)
            for x in (-17.4, 77.4) + ((-9., ) if True else ()):
                for y in (10, 20, 29.4): A(st, "IfcColumn", "Podium column", box(-.3, -.3, 0, .3, .3, H), "column", at=(x, y, 0), Size_mm=600)
            top = H+SLAB if st is L1 else H
            for i in range(32):                                          # south wall: terracotta piers and tall glass
                x = PX0+3*i; dr = st is L1 and i in (24, 25, 7, 8)
                A(st, "IfcPlate", "Terracotta pier", box(-.35, -.35, 0, .35, 0, top), "brick", at=(x, PY0, 0)); A(st, "IfcDoor" if dr else "IfcPlate", "Entrance doors" if dr else "Shop glass", box(.35, -.2, 0 if dr else .4, 2.65, -.12, top-.7), "glass", at=(x, PY0, 0)); A(st, "IfcPlate", "Terracotta band", [box(.35, -.3, top-.7, 2.65, 0, top)]+([] if dr else [box(.35, -.3, 0, 2.65, 0, .4)]), "brick", at=(x, PY0, 0))
            for X, e in ((PX0, -1), (PX1, 1)):
                for i in range(22):
                    y = PY0+3*i; back = y >= 0; g_ = lambda a, b, c, d, t: box(min(e*t[0], e*t[1]), a, c, max(e*t[0], e*t[1]), b, d); A(st, "IfcPlate", "Terracotta pier", g_(-.35, .35, 0, top, (0, .35)), "brick", at=(X, y, 0))
                    if back and st is L1 and e < 0 and i in (13, 14, 15, 16): A(st, "IfcDoor", "Dock door", g_(.35, 2.65, 1.2, 4.4, (.05, .15)), "truck", at=(X, y, 0)); A(st, "IfcPlate", "Terracotta wall", [g_(.35, 2.65, 0, 1.2, (0, .3)), g_(.35, 2.65, 4.4, top, (0, .3))], "brick", at=(X, y, 0))
                    elif back: A(st, "IfcPlate", "Terracotta wall" if e < 0 else "Acoustic louver", g_(.35, 2.65, 0, top, (0, .3)), "brick" if e < 0 else "spandrel", at=(X, y, 0))
                    else: A(st, "IfcPlate", "Shop glass", g_(.35, 2.65, .4, top-.7, (.12, .2)), "glass", at=(X, y, 0)); A(st, "IfcPlate", "Terracotta band", [g_(.35, 2.65, top-.7, top, (0, .3)), g_(.35, 2.65, 0, .4, (0, .3))], "brick", at=(X, y, 0))
            A(st, "IfcWall", "North podium wall", [box(PX0, PY1-.3, 0, -.25, PY1, top), box(W+.25, PY1-.3, 0, PX1, PY1, top), box(-.0, PY1-.3, 0, W, PY1, top)], "brick", LoadBearing="no")
        # ground floor
        z = 0; A(L1, "IfcWall", "Market walls", wall(42, PY0+.4, 42, -.2, .2, 5.6, [(6, 3.0, 3, 0), (20, 6, 3.4, 0)])+wall(PX0+.4, 0, -.3, 0, .2, 5.6, [(4, 1.8, 2.4, 0), (13, 1.8, 2.4, 0)])+wall(W+.3, 0, PX1-.4, 0, .3, 5.6)+wall(W+.15, .3, W+.15, 29.6, .3, 5.6)+wall(-.1, .3, -.1, 29.6, .2, 5.6, [(16, 2.4, 2.8, 0)])+wall(PX0+.4, 18, -.3, 18, .2, 5.6, [(14, 2.4, 2.8, 0)]), "partition", FireRating="2 h")
        A(L1, "IfcWall", "Back of house walls", wall(9.6, 9.6, 50.4, 9.6, .15, 4.6, [(5, 2.4, 2.6, 0), (30, 2.4, 2.6, 0)])+wall(42, .4, 42, 9.4, .15, 4.6, [(4, 1.8, 2.4, 0)]), "partition")
        for i in range(9): A(L1, "IfcFurniture", "Grocery aisle", box(0, 0, 0, 1.0, 13.5, 2.0), "shelf", at=(-14+4.1*i+(.25 if i == 2 else 0), -19.5, 0))
        A(L1, "IfcFurniture", "Produce tables, grown upstairs", [box(-14+5*i, -32+3.4*j, 0, -11+5*i, -30.4+3.4*j, .9) for i in range(7) for j in range(2)], "shelf"); A(L1, "IfcBuildingElementProxy", "Produce", [box(-13.9+5*i, -31.9+3.4*j, .9, -11.1+5*i, -30.5+3.4*j, 1.15) for i in range(7) for j in range(2)], "crop"); A(L1, "IfcFurniture", "Checkouts", [box(23.8+2.4*i, -26, 0, 24.8+2.4*i, -23, .95) for i in range(6)], "equip"); A(L1, "IfcFurniture", "Dairy and frozen cases", box(PX0+1.0, -30, 0, PX0+2.0, -3, 2.1), "equip")
        for i in range(6):
            for j in range(3): A(L1, "IfcFurniture", "Market stall", [box(0, 0, 0, 3.0, 1.8, .9), box(-.05, -.05, 2.3, 3.05, 1.85, 2.4), box(0, 0, .9, .08, .08, 2.3), box(2.92, 0, .9, 3, .08, 2.3), box(0, 1.72, .9, .08, 1.8, 2.3), box(2.92, 1.72, .9, 3, 1.8, 2.3)], "stall", color=("d8893a", "c94f3d", "e6c04a")[(i+j) % 3], at=(45+5.3*i, -31+7.45*j if j < 2 else -9, 0))
        st0 = [box(56.4, -21.8+.5*i, 0, 63.6, -21.3+.5*i, .4*(i+1)) for i in range(15)]; A(L1, "IfcStair", "Market stair", st0, "stone", predef="STRAIGHT_RUN_STAIR")
        # energy center
        for i in range(3): y = 3+8.6*i; A(L1, "IfcEngine", f"Cogeneration engine {i+1}, 3 MW", [box(63, y, .3, 71, y+2.2, 2.9), box(71.2, y+.2, .3, 74, y+2.0, 2.3), box(62.5, y-.2, 0, 74.5, y+2.4, .3)], "engine", predef="INTERNALCOMBUSTION", system="Lighting power", Power_kW=2970); A(L1, "IfcHeatExchanger", f"Exhaust heat recovery {i+1}", box(64, y+2.7, 3.2, 70, y+4.2, 4.7), "equip", system="Heat"); s.pipe(L1, f"Engine flue {i+1}", (67, y+3.45, 4.95), (67, y+3.45, 5.4), .3, "flue", "Exhaust")
        A(L1, "IfcPipeSegment", "Flue header to the tower shaft", [tube((67, 5.0, 5.4), (67, 25, 5.4), .36), tube((67, 7.7, 5.4), (58.4, 7.7, 5.4), .36)], "flue", system="Exhaust"); A(L1, "IfcElectricDistributionBoard", "Generator switchgear, 13.2 kV", box(61.2, 12, 0, 62.2, 22, 2.4), "elec", predef="SWITCHBOARD", system="Lighting power"); s.pipe(L1, "Gas line", (76.5, 29, 1.0), (76.5, 3, 1.0), .1, "gas", "Gas"); A(L1, "IfcFlowTreatmentDevice", "Exhaust scrubber, CO2 for the crops", box(74.5, 25, 0, 77, 28.5, 3.2), "co2", system="Fresh air and CO2")
        A(L1, "IfcTank", "Food waste digester", [cyl(-13, 24.5, 0, 4.2, 2.6)], "co2"); A(L1, "IfcFurniture", "Food bank shelving", [box(-8+2.4*i, 20, 0, -7+2.4*i, 27, 2.4) for i in range(3)], "shelf"); A(L1, "IfcFurniture", "Stock racking", [box(x, 12, 0, x+1.2, 27, 3.2) for x in (11, 14.5, 21.5, 25, 32, 35.5, 42.5, 46)], "rack")
        # second floor
        A(L2, "IfcWall", "Second floor walls", wall(42, PY0+.4, 42, -.2, .15, 3.6, [(6, 1.8, 2.4, 0), (28, 1.8, 2.4, 0)])+wall(12, PY0+.4, 12, -.2, .15, 3.6, [(5, 1.8, 2.4, 0), (29, 1.8, 2.4, 0)])+wall(42.1, -12, PX1-.4, -12, .15, 3.6, [(5, 1.8, 2.4, 0), (26, 1.8, 2.4, 0)])+wall(PX0+.4, 0, -.3, 0, .2, 3.6, [(9, 2.4, 2.6, 0)])+wall(W+.3, 0, PX1-.4, 0, .3, 4.6)+wall(W+.15, .3, W+.15, 29.6, .3, 4.6)+wall(-.1, .3, -.1, 29.6, .2, 4.6, [(8, 2.4, 2.8, 0), (22, 2.4, 2.8, 0)]), "partition")
        A(L2, "IfcFurniture", "Food hall tables", [cyl(45+3.4*i, -33+3.6*j, 0, .75, .6) for i in range(10) for j in range(6) if not (54 < 45+3.4*i < 66 and -24 < -33+3.6*j < -12)], "shelf"); A(L2, "IfcFurniture", "Kitchen classroom benches", [box(45+5.6*i, -8, 0, 49+5.6*i, -6.6, .92) for i in range(5)], "shelf"); A(L2, "IfcFurniture", "Desks", [box(-15+4*i, -32+4.5*j, 0, -12.5+4*i, -30.7+4.5*j, .74) for i in range(6) for j in range(6)], "shelf"); A(L2, "IfcFurniture", "Community hall seating", [box(16, -30+2.2*j, 0, 36, -29.4+2.2*j, .45) for j in range(8)], "shelf")
        for i in range(3): A(L2, "IfcConveyor" if False else "IfcTransportElement", f"Packing line {i+1}", [box(12, 3.2+7.6*i, .7, 40, 4.4+7.6*i, .95), box(22, 2.9+7.6*i, .95, 27, 4.7+7.6*i, 2.1)]+[box(13+3*j, 3.3+7.6*i, 0, 13.1+3*j, 4.3+7.6*i, .7) for j in range(10)], "equip", predef="NOTDEFINED")
        A(L2, "IfcFurniture", "Cold store racking", [box(x, 3, zz, x+1.2, 27, zz+.08) for x in (-16, -12.8, -8.5, -5.4, -2.6) for zz in (.2, 1.6, 3.0)], "rack")
    def greenhouse(s):
        A = s.a; st = s.S["L3"]; bays = 7; w = (GX1-GX0)/bays; e, r = 4.2, 5.9; mid = w/2
        frame, glass = [], []
        for b in range(bays):
            x = GX0+b*w
            for a, za, c, zc in ((0, e, mid, r), (mid, r, w, e)): glass.append(("ext", ("poly", ((a, za), (c, zc), (c, zc+.05), (a, za+.05)), ()), (x, GY1, 0), (0, -1, 0), GY1-GY0, (1, 0, 0)))
        A(st, "IfcPlate", "Greenhouse roof glass, diffuse low-iron", glass, "glass", U=2.7, LightThrough=.78); A(st, "IfcPlate", "Greenhouse side glass", poly(rectpts(GX0-.05, GY0-.05, GX1+.05, GY1+.05), .3, e, [rectpts(GX0, GY0, GX1, GY1)]), "glass", U=2.7)
        A(st, "IfcMember", "Greenhouse frame", [box(GX0+b*w-.06, y-.06, 0, GX0+b*w+.06, y+.06, e) for b in range(bays+1) for y in (GY0, GY0+7.25, GY0+14.5, GY0+21.75, GY1)]+[box(GX0+b*w-.1, GY0, e-.12, GX0+b*w+.1, GY1, e) for b in range(bays+1)], "column"); A(st, "IfcWall", "Greenhouse curb", [box(GX0-.1, GY0-.1, 0, GX1+.1, GY0, .3), box(GX0-.1, GY1, 0, GX1+.1, GY1+.1, .3)], "slab")
        for i in range(50):
            x = GX0+1.25+1.64*i; crop = "Tomato row" if i < 25 else "Pepper row" if i < 38 else "Cucumber row"; A(st, "IfcBuildingElementProxy", crop, [box(-.25, GY0+1.6, .8, .25, GY1-3, 3.0)], "vine", at=(x, 0, 0)); A(st, "IfcFurniture", "Vine gutter", box(-.15, GY0+1.4, .55, .15, GY1-2.8, .7), "rack", at=(x, 0, 0))
        A(st, "IfcLightFixture", "Greenhouse lamps", [box(GX0+3+6.6*i, GY0+2, 3.7, GX0+3.15+6.6*i, GY1-3, 3.8) for i in range(13)], "lamp", predef="DIRECTIONSOURCE", system="Lighting power")
        s.pipe(st, "Greenhouse heating main", (GX0+.6, GY1-1.6, .4), (GX1-.6, GY1-1.6, .4), .06, "gas", "Heat"); s.pipe(st, "Greenhouse nutrient main", (GX0+.6, GY1-1.2, .4), (GX1-.6, GY1-1.2, .4), .05, "nutrient", "Nutrient water")
    # ---------------------------------------------------------------- the four acres
    def site(s):
        A = s.a; st = s.M.storey("Site", 0, "site"); X0, X1, Y0, Y1 = (SITE[k] for k in ("x0", "x1", "y0", "y1"))
        A(st, "IfcGeographicElement", "Ground", poly(rectpts(X0-22, Y0-22, X1+22, Y1+16), -.75, -.25, [rectpts(-3, -4, W+3, D+4)]), "ground", predef="TERRAIN")
        rd = lambda n, *b: A(st, "IfcCivilElement", n, box(b[0], b[1], -.25, b[2], b[3], -.1), "road"); rd("Street, south", X0-22, Y0-20, X1+22, Y0-8); rd("Drive aisle", X0+4, Y0+14, X1-4, Y0+20.5); rd("Service road", X0+4, Y0+20.5, X0+12, Y1-2); rd("Loading apron", X0+12, 2, PX0-.5, 28); rd("Rear lane", X0+12, Y1-9, X1-4, Y1-2); rd("East lane", X1-12, Y0+20.5, X1-4, Y1-9)
        for y0, y1 in ((Y0+8.5, Y0+14), (Y0+20.5, Y0+26)):
            A(st, "IfcCivilElement", "Parking bays", box(X0+14, y0, -.25, X1-14, y1, -.12), "road"); A(st, "IfcSolarDevice", "Solar parking canopy", ("ext", ("poly", ((y0-.3, 3.2), (y1+.3, 3.9), (y1+.3, 4.0), (y0-.3, 3.3)), ()), (X0+14, 0, 0), (1, 0, 0), X1-X0-28, (0, 1, 0)), "canopy", predef="SOLARPANEL", kWp=round((X1-X0-28)*6.1*.215)); A(st, "IfcMember", "Canopy posts", [box(x, (y0+y1)/2-.12, -.2, x+.24, (y0+y1)/2+.12, 3.4) for x in range(int(X0+17), int(X1-14), 9)], "mullion")
            for i in range(int((X1-X0-30)/2.8)):
                if (i*7+int(y0)) % 5 < 3: A(st, "IfcBuildingElementProxy", "Car", [box(0, 0, .15, 1.8, 4.4, .85), box(.1, 1.0, .85, 1.7, 3.4, 1.45)], "car", color=("c94f3d", "e8e4da", "4a6b8a", "2f3436", "9aa7a0")[(i*3+int(y0)) % 5], at=(X0+15+2.8*i, y0+.5, -.12))
        A(st, "IfcCivilElement", "Market plaza", box(X0+14, Y0+26, -.25, X1-14, PY0-.4, -.05), "walk"); A(st, "IfcCivilElement", "Sidewalk", box(X0-22, Y0-8, -.25, X1+22, Y0-4.5, -.08), "walk"); A(st, "IfcCivilElement", "East path", box(PX1+.5, PY0, -.25, X1-12, PY1, -.06), "walk")
        for i in range(8): A(st, "IfcFurniture", "Farm stand, open air", [box(0, 0, 0, 3, 2, .85), box(-.2, -.2, 2.4, 3.2, 2.2, 2.5), box(0, 0, .85, .1, .1, 2.4), box(2.9, 0, .85, 3, .1, 2.4), box(0, 1.9, .85, .1, 2, 2.4), box(2.9, 1.9, .85, 3, 2, 2.4)], "stall", color=("e6c04a", "d8893a", "c94f3d", "f2efe6")[i % 4], at=(X0+24+11.5*i, Y0+29.2, -.05))
        rng = random.Random(4); T_ = [(X0-14+9.2*i, Y0-2.2) for i in range(18)]+[(X0+18+10.4*i, Y0+34.6) for i in range(10)]+[(X1-1.4, Y0+24+9*i) for i in range(10)]+[(X0+1.6, Y0+24+9*i) for i in range(10)]+[(X0+16+9.5*i, Y1+1.5) for i in range(12)]
        for x, y in T_: r = rng.uniform(1.7, 2.6); q = rng.uniform(.9, 1.15); A(st, "IfcGeographicElement", "Street tree", [blob(0, 0, 4.4*q, r, 2.1*q), ("mesh",)+as_mesh_box(-.13, -.13, -.2, .13, .13, 2.9*q)], "tree", color=("4f8f3f", "6aa84a", "3f7d3a")[int(r*10) % 3], at=(round(x, 2), round(y, 2), 0))
        A(st, "IfcGeographicElement", "Rain gardens", [box(X0+14, Y0+2.2, -.3, X1-14, Y0+6.6, -.16), box(X0+12.5, 29.5, -.3, X0+19.5, Y1-10, -.16)], "bed")
        for i in range(3): A(st, "IfcBuildingElementProxy", "Delivery truck", [box(0, 0, .9, 8.4, 2.4, 3.6), box(8.5, .1, .5, 10.4, 2.3, 2.9)], "truck", at=(PX0-9.3-1.6, 4.0+6*i, -.1)) if False else A(st, "IfcBuildingElementProxy", "Delivery truck", [box(1.9, 0, .9, 9.2, 2.4, 3.6), box(0, .1, .5, 1.8, 2.3, 2.9)], "truck", at=(PX0-10.2, 3.3+3*i, -.1))
        for i in range(34): x, y = rng.uniform(X0+18, X1-18), rng.uniform(Y0+27, PY0-2); A(st, "IfcBuildingElementProxy", "Person, for scale", [box(-.2, -.12, 0, .2, .12, 1.45), box(-.11, -.11, 1.47, .11, .11, 1.72)], "person", color=("35506b", "a8442f", "d8a23a", "5b7f4a", "e8e4da")[i % 5], at=(round(x, 2), round(y, 2), -.05))
        for n_, a, b, r_, tag, sy in (("Water main, 8 in", (X1-9, Y0-10, -1.6), (X1-9, 24, -1.6), .1, "fresh", "Water"), ("Fire main loop, 8 in", (X0+8, Y0-10, -1.6), (X0+8, Y1-6, -1.6), .1, "sprinkler", "Sprinklers"), ("Gas service, 6 in, high pressure", (X1-7, Y0-10, -1.2), (X1-7, 31.5, -1.2), .08, "gas", "Gas"), ("Sewer, 8 in", (X0+15, 1, -2.4), (X0+15, Y0-10, -2.9), .1, "drain", "Drain and return"), ("Storm drain, 18 in", (X0+18, Y0+4, -1.9), (X1-18, Y0+4, -1.9), .23, "tank", "Water"), ("Electric duct bank, 13.2 kV", (X1-5, Y0-10, -1.1), (X1-5, 33.5, -1.1), .2, "power", "Lighting power"), ("Fiber", (X0+11, Y0-10, -1.0), (X0+11, 20, -1.0), .06, "poe", "Data and PoE")): s.pipe(st, n_, a, b, r_, tag, sy)
        w1 = s.pipe(st, "Cooling well casing, 45 gallons a minute", (X1-14, 40, -6), (X1-14, 40, .4), .15, "well", "Condenser water", Shown="Top 6 m only; depth set by a test well"); w2 = s.pipe(st, "Cooling well line, 2 in, not drinking water", (X1-14, 40, -1.6), (54.35, 40, -1.6), .04, "well", "Condenser water"); w3 = s.pipe(st, "Cooling well line to the tower", (54.35, 40, -1.6), (54.35, 30.6, -1.6), .04, "well", "Condenser water"); s.link(w1, w2, w3)
        A(st, "IfcPump", "Cooling well pump and meter", box(X1-14.6, 41, 0, X1-13.4, 42, 1.3), "equip", system="Condenser water", Flow_gpm=45)
        A(st, "IfcTransformer", "Utility transformers", [box(X1-11+0, 33+3.4*i-3, 0, X1-8.2, 35.4+3.4*i-3, 2.2) for i in range(1)], "elec", system="Lighting power")
def as_mesh_box(x0, y0, z0, x1, y1, z1): P = ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)); return P, ((0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7))
