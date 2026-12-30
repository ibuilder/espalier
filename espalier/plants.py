"""Plants as lists of organs. Each organ has a birthday, a growing time and a last day, so one description gives the plant at any age.
The web page and the IFC file both draw from this list. Shapes are simple on purpose; they show habit, size and timing, not botany."""
import math, random
from .crops import C
GA = 2.39996                                                                # golden angle, radians: how leaves space themselves
LOOK = {  # leaf colour, second colour, leaf shape, number of leaves or nodes
 "baby_lettuce": ("8ccb55", "a9d676", "oval", 9), "head_lettuce": ("6fb544", "a8d67c", "oval", 34), "spinach": ("2f7d38", "4b9a4b", "oval", 8), "baby_kale": ("4f8062", "79a184", "lobed", 9), "chard": ("3f8f44", "d23b5a", "oval", 8), "arugula": ("4f9a45", "7fbf69", "lobed", 9), "mustards": ("6d3f6e", "6aa84f", "lobed", 10), "bok_choy": ("3f9143", "eef4e2", "oval", 12), "watercress": ("3c8c40", "5aa650", "oval", 8),
 "micro_radish": ("7cc24d", "d94f7a", "seed", 2), "micro_broccoli": ("6cb84a", "a9cf8c", "seed", 2), "pea_shoots": ("6fbf4f", "9ad27a", "oval", 6), "sunflower_shoots": ("5aa83e", "d6e6b8", "seed", 2),
 "basil": ("4aa53a", "79c457", "oval", 7), "cilantro": ("4f9f43", "7cba5f", "lobed", 7), "parsley": ("2f8339", "5ba553", "lobed", 8), "dill": ("5f9f4e", "8fbf6a", "strap", 9), "mint": ("3f9a4c", "6bb768", "oval", 8), "chives": ("4c9440", "6fb35b", "strap", 16),
 "strawberry": ("3b8a3a", "d62839", "oval", 9), "dwarf_tomato": ("3f8a3c", "e0322b", "lobed", 9), "tomato": ("3a8038", "dd2e26", "lobed", 20), "pepper": ("3d8a3f", "e8a21c", "oval", 18), "cucumber": ("4a9240", "3f7f2f", "lobed", 18), "eggplant": ("4c8250", "4a2352", "oval", 16), "green_beans": ("4a9a3f", "7fbf4f", "oval", 9), "edamame": ("4d9441", "8cba4f", "oval", 9),
 "radish": ("5aa845", "d8294f", "lobed", 7), "baby_carrot": ("5aa64a", "f07f1e", "strap", 9), "baby_beet": ("477f3d", "7d1e3f", "oval", 7), "green_onion": ("4d9b46", "f2f2e6", "strap", 6), "potato": ("3f8540", "d8b978", "oval", 9),
 "oyster": ("b9b2a4", "8d8a86", "cap", 14), "lions_mane": ("f3ead6", "f3ead6", "ball", 3), "shiitake": ("7a4a2b", "e6d6bd", "cap", 12), "viola": ("4f9a4a", "7a45b8", "oval", 10), "wheat": ("8fae4a", "d9b24a", "strap", 7)}
def organs(key):
    """Each organ: [kind, shape, born, days to full size, last day, height share, turn, tilt, length m, width m, colour, droop, x, y]. Days run from sowing."""
    c = C[key]; leaf, two, shp, n = LOOK[key]; rnd = random.Random(key); G0 = c["germ"]; T = c["germ"]+c["nursery"]+c["first"]; end = T+c["window"]; H = c["height"]/100; O = []; form = c["form"]; A = O.append
    def L(b, d, e, hf, az, el, l, w, col=leaf, s=shp, bend=.6, x=0., y=0.): A(["leaf", s, round(b, 1), round(max(d, 1), 1), round(e, 1), round(hf, 3), round(az % 6.2832, 3), round(el, 3), round(l, 4), round(w, 4), col, round(bend, 2), round(x, 4), round(y, 4)])
    def O_(k, b, d, e, hf, az, el, l, w, col, x=0., y=0.): A([k, "", round(b, 1), round(max(d, 1), 1), round(e, 1), round(hf, 3), round(az % 6.2832, 3), round(el, 3), round(l, 4), round(w, 4), col, 0, round(x, 4), round(y, 4)])
    nc = round(c["window"]/21); cuts = [T]+[T+c["window"]*(i+1)/nc for i in range(nc)]        # leaf crops are cut about every three weeks, the last time on the last day
    if form not in ("micro", "mushroom"):                                   # the two seed leaves, gone after three weeks
        for i in range(2): L(max(0, G0-2), 3, G0+20, 0, i*math.pi, 1.0, .024, .011, "9fcf6a", "seed", .9)
    if form == "rosette" or form == "flower":
        span = T-G0
        for i in range(n):
            q = i/max(1, n-1); L(G0+q*span*.72, span*(.42 if n < 14 else .5), 1e4, .02, i*GA, .55+.85*q, H*(1.05-.4*q), H*(.5 if shp == "oval" else .42), leaf if i % 3 else two if key in ("head_lettuce", "baby_lettuce", "mustards") else leaf, bend=.75-.95*q if n > 20 else .7-.4*q)
        if key in ("bok_choy", "chard"):
            for i in range(n): O_("stem", G0+i/n*span*.7, span*.45, 1e4, 0, i*GA, .7+.6*i/n, H*.5, H*(.11 if key == "bok_choy" else .035), two)
        if form == "flower":
            for i in range(34): b = T-12+i*2.1; l = H*(1.0+.25*rnd.random()); O_("stem", b, 5, b+15, 0, i*GA*1.3, 1.05, l, .0016, "7fb05a"); O_("flower", b, 5, b+15, 0, i*GA*1.3, 1.05, l, .034, two if i % 3 else "f0c23a")
    elif form == "micro":
        O_("stem", 0, T, 1e4, 0, 0, 1.52, H*.82, .0022 if key != "sunflower_shoots" else .004, two)
        for i in range(n): L(G0*.6+(i > 1)*i*.8, T*.6, 1e4, .8 if i < 2 else .3+.12*i, i*math.pi+rnd.random()*.3, .35, H*(.2 if key != "sunflower_shoots" else .3), H*(.14 if key != "sunflower_shoots" else .15), bend=.2)
    elif form in ("bush", "feather"):
        prev = G0
        for j, cut in enumerate(cuts):
            fl = 1. if j == 0 else .85; span = cut-prev; O_("trunk", prev, span, cut, 0, 0, 1.57, H*.9*fl, .0045, two)
            for i in range(n):
                for s_ in range(2 if form == "bush" else 5): L(prev+i/n*span*.7, span*.4, cut, .12+.88*i/(n-1), i*1.57+s_*(math.pi if form == "bush" else 1.257)+.3*rnd.random(), .45 if form == "bush" else .7, H*(.33 if form == "bush" else .3)*(1.15-.5*abs(i/n-.4)), H*(.21 if form == "bush" else .012), bend=.5)
            prev = cut
    elif form == "grass":
        prev = G0
        for cut in cuts:
            for i in range(n): L(prev+i/n*(cut-prev)*.45, (cut-prev)*.6, cut, 0, i*GA, 1.25+.2*rnd.random(), H*(.8+.25*rnd.random()), .006 if key != "wheat" else .011, bend=.35 if key != "wheat" else .7, x=.006*math.cos(i*GA), y=.006*math.sin(i*GA))
            prev = cut
        if key == "wheat":
            for i in range(3): O_("trunk", G0+18, 30, 1e4, 0, i*2.1, 1.5, H*(.78+.05*i), .003, "a9b85a", .012*i, 0); O_("pod", G0+48, 14, 1e4, 1.0+.02*i, i*2.1, 1.5, .085, .013, two, .012*i, 0)
        if key == "green_onion": O_("root", G0+10, T-14, 1e4, 0, 0, 0, .05, .009, two)
    elif form == "strawberry":
        for i in range(30):
            b = -16+i*12.; 
            if b > end: break
            az = i*GA; l = H*(.62+.2*rnd.random()); O_("stem", max(0, b), 14, b+95, 0, az, .95, l, .0028, "6aa25a")
            for s_ in (-.75, 0, .75): L(max(0, b), 16, b+95, .0, az+s_*.55, .35, H*.32, H*.24, bend=.5, x=l*math.cos(.95)*math.cos(az), y=l*math.cos(.95)*math.sin(az)); O[-1][5] = round(l*math.sin(.95)/H, 3)
        for i in range(44):
            b = T-28+i*6.8
            if b+28 > end+6: break
            az = i*1.9+.4; r = .15+.05*rnd.random(); x, y = r*math.cos(az), r*math.sin(az); O_("stem", b-6, 8, b+28, 0, az, .5, r*1.12, .0018, "8fb86a"); O_("flower", b, 3, b+9, .28, az, 1.2, 0, .026, "ffffff", x, y); O_("berry", b+9, 19, b+28, .26, az, 0, .034, .026, two, x, y)
    elif form == "vine":
        tall = c["place"] == "greenhouse"; grow = (T-G0)*1.55 if tall else (T-G0)*.75; O_("trunk", G0, grow, 1e4, 0, 0, 1.57, H, .007 if tall else .005, "6f9f55"); size = .42 if tall else .17
        fr = dict(tomato=("berry", .075, .075, 5, 45), dwarf_tomato=("berry", .024, .024, 5, 38), pepper=("berry", .095, .08, 2, 55), cucumber=("pod", .24, .045, 2, 16), eggplant=("pod", .18, .075, 1, 26), green_beans=("pod", .11, .009, 3, 14), edamame=("pod", .055, .012, 4, 24))[key]
        for i in range(n):
            q = (i+1)/n; b = G0+grow*q; L(b, 18, 1e4, q*.985, i*GA, .35, size*(1.1-.25*q), size*(.62 if shp == "lobed" else .45), bend=.8)
            if q < (.18 if tall else .3): continue
            for r_ in range(1+int(c["window"]//(fr[4]+12)) if not tall else 1):
                b0 = max(T-fr[4]-4, b+8)+r_*(fr[4]+12)+(i % 4)*4
                if tall: b0 = max(b+6, T-fr[4]+(q-.18)*c["window"]*.5)
                if key in ("edamame",): b0 = T-fr[4]-6
                O_("flower", b0-5, 3, b0+3, q*.95, i*GA+2.2, .2, .05, .02, "f4dc4a" if key in ("tomato", "dwarf_tomato", "cucumber") else "f3eef8" if key != "eggplant" else "a884d0")
                for s_ in range(fr[3]): O_("hang_"+fr[0], b0+2+s_*2, fr[4], b0+fr[4]+10, q*.95-(.045*s_/H if fr[0] == "berry" and tall else 0), i*GA+2.2+.6*s_, 0, fr[1], fr[2], two)
    elif form == "root":
        span = T-G0; tub = key == "potato"
        if tub:
            O_("trunk", 0, span*.6, 1e4, 0, 0, 1.57, H*.85, .008, "6f9f55")
            for i in range(n): [L(i/n*span*.45, 20, 1e4, .15+.8*i/n, i*1.4+s_*2.09, .4, H*.26, H*.15, bend=.6) for s_ in range(3)]
            for i in range(9): O_("tuber", T-52+i*3, 45, 1e4, 0, i*GA, 0, .035+.012*rnd.random(), .035, two, .05*math.cos(i*GA)*(1+i % 3*.7), .05*math.sin(i*GA)*(1+i % 3*.7)); O[-1][5] = -round(.09+.05*(i % 3), 3)
        else:
            for i in range(n):
                L(G0+i/n*span*.6, span*.4, 1e4, 0, i*GA, 1.0+.3*i/n, H*(1.05-.2*i/n), H*(.3 if shp != "strap" else .02), bend=.5)
                if key == "baby_carrot": [L(G0+i/n*span*.6, span*.4, 1e4, 0, i*GA+s_, 1.0+.1*abs(s_), H*.8, H*.03, bend=.4) for s_ in (-.25, .25)]
            O_("root" if key == "baby_carrot" else "bulb", G0+span*.3, span*.65, 1e4, 0, 0, 0, .1 if key == "baby_carrot" else .03 if key == "radish" else .042, .013 if key == "baby_carrot" else .028 if key == "radish" else .04, two)
    elif form == "mushroom":
        O_("block", 0, max(1, c["nursery"]), 1e4, 0, 0, 0, .15, .15, "9a7b57" if key != "shiitake" else "6b4a30")
        fl = 2 if c["window"] < 30 else 3; gap = c["window"]/max(1, fl-1)*.95
        for k in range(fl):
            t0 = T+k*gap
            for i in range(n): x, y = (rnd.random()-.5)*.13, (rnd.random()-.5)*.13; O_("ball" if shp == "ball" else "cap", t0-9+rnd.random()*2, 8, t0+.9, 0, i*GA, 0, H*(.45+.4*rnd.random())*(1 if k == 0 else .75), .055*(.7+.6*rnd.random())*(1 if shp != "ball" else 1.7), leaf if i % 3 else two, x, y)
    return O
# ---- the same organs as triangles, for the IFC file
PROF = dict(oval=(.12, .8, .95, .5, .04), strap=(.7, 1, .9, .6, .05), lobed=(.12, .95, .6, .85, .06), seed=(.12, .5, 1, .8, .1))
ease = lambda u: u*u*(3-2*u)
def mesh(key, day, detail=6):
    """{colour: (points, triangles)} of one plant at that age."""
    R = {}
    H = C[key]["height"]/100; VINE = C[key]["form"] == "vine"; GROW = (lambda u: u) if VINE else ease; ST = [o for o in organs(key) if o[0] == "trunk"]
    def top(t): v = [o[8]*GROW(min(1, max(0, (t-o[2])/o[3]))) for o in ST if o[2] < t <= o[4]]; return max(v) if v else (H if not ST else 0)
    def put(col, P, F): q = R.setdefault(col, ([], [])); b = len(q[0]); q[0].extend(P); q[1].extend(tuple(i+b for i in f) for f in F)
    def ring(ax, rad, n=detail): return [(ax[0]+rad*math.cos(2*math.pi*i/n), ax[1]+rad*math.sin(2*math.pi*i/n), ax[2]) for i in range(n)]
    def lathe(col, base, prof, n=detail):
        P = []; [P.extend(ring((base[0], base[1], base[2]+z), max(r, .0006), n)) for z, r in prof]; F = [q for k in range(len(prof)-1) for i in range(n) for q in ((k*n+i, k*n+(i+1) % n, (k+1)*n+i), (k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i))]; P += [(base[0], base[1], base[2]+prof[0][0]), (base[0], base[1], base[2]+prof[-1][0])]; a, b = len(P)-2, len(P)-1; m = (len(prof)-1)*n; F += [(a, (i+1) % n, i) for i in range(n)]+[(b, m+i, m+(i+1) % n) for i in range(n)]; put(col, P, F)
    ht = top(day)
    for k, s, b, d, e, hf, az, el, l, w, col, bend, x, y in organs(key):
        if not (b < day <= e): continue
        g = ease(min(1, (day-b)/d)); 
        if g < .04: continue
        z = hf*(ht if ST and not VINE else H); g = max(.001, min(1, (day-b)/d)) if VINE and k == "trunk" else g
        if k == "leaf":
            P = []; p = [x, y, z]; a = el; W_ = PROF[s]; st = l*g/4; L_ = (-math.sin(az), math.cos(az))
            for j in range(5):
                hw = w*g*W_[j]/2; p[2] = max(p[2], .003); P += [(p[0]+L_[0]*hw, p[1]+L_[1]*hw, p[2]+hw*.25), (p[0], p[1], p[2]), (p[0]-L_[0]*hw, p[1]-L_[1]*hw, p[2]+hw*.25)]; p = [p[0]+st*math.cos(a)*math.cos(az), p[1]+st*math.cos(a)*math.sin(az), p[2]+st*math.sin(a)]; a -= bend/2
            put(col, P, [q for j in range(4) for m in range(2) for q in ((3*j+m, 3*j+m+1, 3*j+m+3), (3*j+m+1, 3*j+m+4, 3*j+m+3))])
        elif k == "trunk": lathe(col, (x, y, 0), [(0, w), (l*g*.6, w*.8), (l*g, w*.5)], 5)
        elif k == "stem":
            q = (x+l*g*math.cos(el)*math.cos(az), y+l*g*math.cos(el)*math.sin(az), z+l*g*math.sin(el)); A_ = ring((x, y, z), w/2+.0008, 4); B_ = ring(q, w/2+.0005, 4); put(col, A_+B_, [t for i in range(4) for t in ((i, (i+1) % 4, 4+i), ((i+1) % 4, 4+(i+1) % 4, 4+i))]+[(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7)])
        elif k in ("berry", "bulb", "tuber", "hang_berry"):
            r = w*g/2; q = (x+.07*math.cos(az), y+.07*math.sin(az), z-r*2) if k[0] == "h" else (x, y, (-.45*l*g if k == "bulb" else hf if k == "tuber" else z)); lathe(col, q, [(-r, r*.3), (-r*.4, r*.92), (r*.4, r*.95), (r, r*.3)])
        elif k in ("pod", "hang_pod"):
            r = w*g/2; up = k == "pod"; q = (x+(0 if up else .07*math.cos(az)), y+(0 if up else .07*math.sin(az)), z-(0 if up else l*g)); lathe(col, q, [(0, r*.4), (l*g*.2, r), (l*g*.8, r*.95), (l*g, r*.35)])
        elif k == "root": lathe(col, (x, y, 0), [(-l*g, .001), (-l*g*.4, w*g*.75), (0, w*g)])
        elif k == "flower": q = (x+l*math.cos(az)*math.cos(el), y+l*math.sin(az)*math.cos(el), z+l*math.sin(el)) if l else (x, y, z); lathe(col, q, [(0, w*g*.2), (w*g*.25, w*g*.5), (w*g*.3, w*g*.1)])
        elif k == "block": put(col, [(-w/2, -w/2, 0), (w/2, -w/2, 0), (w/2, w/2, 0), (-w/2, w/2, 0), (-w/2, -w/2, l), (w/2, -w/2, l), (w/2, w/2, l), (-w/2, w/2, l)], [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)])
        elif k == "cap": lathe(col, (x, y, .15), [(0, w*g*.16), (l*g*.7, w*g*.18), (l*g*.72, w*g*.5), (l*g*.88, w*g*.42), (l*g, w*g*.12)])
        elif k == "ball": lathe(col, (x, y, .15), [(0, w*g*.2), (w*g*.35, w*g*.5), (w*g*.75, w*g*.42), (w*g, w*g*.12)])
    return R
