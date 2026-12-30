"""An IFC room with every crop at five ages, each on its own tray at real size. Tap a plant to see its age, stage and yearly harvest."""
import math
from . import crops as cr, plants as pl, geo as g
AGES = ("Sprouted", "Leaving the nursery", "Halfway", "First harvest", "Last harvest")
def ages(c):
    a = max(1, c["germ"]+1); b = max(a, c["germ"]+c["nursery"]); d = c["germ"]+c["nursery"]+c["first"]; e = d+c["window"]; R = []
    for n, t in zip(AGES, (a, b, (b+d)/2, d, e)):
        t = round(t)
        if not R or t > R[-1][1]: R.append((n, t))
    return R
def build(path):
    M = g.Model("Espalier crops"); st = M.storey("Crop showroom", 0, "Every crop at up to five ages, real size"); y = 0; col = 0; PX, PY = .62, .50; per = math.ceil(len(cr.C)/4)
    for i, (k, c) in enumerate(cr.C.items()):
        x0 = (i//per)*(5*PX+.7); y0 = -(i % per)*PY; tall = c["place"] == "greenhouse"; m = cr.model(c)
        for j, (stage, t) in enumerate(ages(c)):
            x = x0+j*PX; w, d = .46, .32; name = f"{c['name']}, day {t}"; P = dict(Crop=c["name"], CropGroup=c["group"], Stage=stage, Day=t, HarvestKgPerM2Year=round(m["y"], 1), DaysToFirstHarvest=m["days"], LightMolPerDay=c["dli"])
            M.add(st, "IfcFurniture", name+", tray", [g.box(-w/2, -d/2, -.04, w/2, d/2, 0)], "rack", color="e9ece6", at=(x, y0, .9), Crop=c["name"])
            dens = c["density"] if t > c["germ"]+c["nursery"] or not c["nurs_density"] else c["nurs_density"]; n = 1 if tall or c["place"] == "mushroom" else max(1, min(24, round(c["density"]*w*d))); p = 1/math.sqrt(dens); nx = max(1, round(math.sqrt(n*1.4))); ny = max(1, round(n/nx)); B = pl.mesh(k, t, 5)
            if not B: B = {"8a6f52": ([(0, 0, 0), (.004, 0, 0), (0, .004, 0), (0, 0, .004)], [(0, 2, 1), (0, 1, 3), (0, 3, 2), (1, 2, 3)])}
            for h, (V, F) in B.items():
                S = []; T = []
                for a in range(nx*ny):
                    dx, dy = ((a % nx)-(nx-1)/2)*p, ((a//nx)-(ny-1)/2)*p; r = a*2.1; ca, sa = math.cos(r), math.sin(r); o = len(S); S += [(dx+u*ca-v*sa, dy+u*sa+v*ca, q) for u, v, q in V]; T += [tuple(q+o for q in f) for f in F]
                M.add(st, "IfcGeographicElement", name, [("mesh", tuple(S), tuple(T), "sheet")], "crop", color=h, at=(x, y0, .9), **P)
    return M.close(path, "Espalier crops, each at up to five ages")
