"""Writes docs/crops.json for the growing page: every crop, its life, its numbers for one hall, and its organs."""
import json, pathlib
from espalier import crops as cr, plants as pl
def verdict(c, m):
    if c["key"] == "wheat": return "Do not grow it here. It stands in to show why staples belong in fields."
    if c["group"] == "Microgreens": return "Grow it, but only a few racks. The market is tiny."
    if c["place"] == "greenhouse": return "Fine on the roof, where the sun does most of the work. It is there for the market, not the profit."
    if m["left"] <= 0: return "Do not grow it here. It costs more to grow than it sells for."
    if m["after"] > 5e5: return "A core crop. It pays for its space." if m["market"] >= .9 else "It pays for its space, up to what buyers will take."
    if m["after"] >= -9e5: return "Grow a little for variety. It covers its running costs and about pays for its space."
    return "Only on order. It covers its running costs but not its space."
def data():
    R = {}
    for k, c in cr.C.items():
        m = cr.model(c); u = cr.SRC[c["src"]]
        R[k] = dict(name=c["name"], group=c["group"], place=c["place"], form=c["form"], H=c["height"]/100, density=c["density"], nurs=c["nurs_density"], germ=c["germ"], days=m["days"], total=m["days"]+c["window"], stages=cr.stages(c), temp=c["temp"], dli=c["dli"], ec=c["ec"], ph=c["ph"], price=c["price"], start=c["start"], stop=c["stop"], watch=c["watch"], src=u, verdict=verdict(c, m), m={q: round(v, 3) for q, v in m.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}, o=pl.organs(k))
    b = {k: v for k, v in cr.best().items() if v >= .05}; b["head_lettuce"] = round(b["head_lettuce"]+9-sum(b.values()), 2)        # crumbs under a twentieth of a hall go to lettuce
    return dict(crops=R, plan=cr.PLAN, best=b)
if __name__ == "__main__": p = pathlib.Path("docs/crops.json"); p.write_text(json.dumps(data(), separators=(",", ":"))); print(p.stat().st_size)
