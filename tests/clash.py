"""Collision check on the real solids: services against services, racks, structure and cranes. Walls and slabs are crossed in sleeves, so those pairs are counted apart."""
import collections, numpy as np, manifold3d, ifcopenshell, ifcopenshell.geom as G, ifcopenshell.util.element as ue, sys, json
SVC = {"chw", "nutrient", "drain", "sprinkler", "power", "poe", "air", "fresh", "flue", "gas", "tank", "cond", "well"}; PLANT = {"tower", "cooler", "equip", "engine", "elec", "rack", "crane", "shelf", "lift", "fish", "stall"}; HARD = {"tower", "rack", "column", "beam", "crane", "cooler", "equip", "elec", "engine", "stair", "lift", "slab", "core", "partition", "lamp", "crop", "door", "shelf"}
def run(path="docs/ifc/espalier-tower.ifc"):
    m = ifcopenshell.open(path); s = G.settings(); s.set("use-world-coords", True); it = G.iterator(s, m, 2, include=[e for e in m.by_type("IfcElement") if e.Representation]); it.initialize(); P = []
    while True:
        q = it.get(); e = m.by_guid(q.guid); g = ue.get_psets(e)["Massing_Espalier"]["Group"]
        if g in SVC | HARD | PLANT:
            V = np.array(q.geometry.verts, np.float32).reshape(-1, 3); F = np.array(q.geometry.faces, np.uint32).reshape(-1, 3); M = manifold3d.Mesh(V, F); M.merge(); P.append((g, e.Name, V.min(0), V.max(0), manifold3d.Manifold(M), ue.get_container(e).Name.split()[0], e.is_a()))
        if not it.next(): break
    lo, hi = np.array([p[2] for p in P]), np.array([p[3] for p in P]); C = collections.Counter(); ex = {}; sl = collections.Counter(); tested = 0
    for i, a in enumerate(P):
        if a[0] not in SVC | PLANT: continue
        for j in np.where(np.all(lo < hi[i]-.004, 1) & np.all(hi > lo[i]+.004, 1))[0]:
            b = P[j]
            if j == i or b[0] == a[0] or (b[0] in SVC and j < i): continue
            if a[0] in PLANT and b[0] not in ("column", "beam") + (("core",) if a[0] != "lift" else ()): continue                    # plant and furniture against the frame
            tested += 1; v = (a[4] ^ b[4]).volume()
            if v < 2e-5: continue
            if a[0] in SVC and b[0] in ("slab", "core", "partition"): sl[(a[0], b[0])] += 1; continue
            if b[0] == "equip" and "pipe" in a[1].lower(): continue
            k = (a[0], a[1], b[0], b[1]); C[k] += 1; ex[k] = (a[5], np.round((np.maximum(a[2], b[2])+np.minimum(a[3], b[3]))/2, 2).tolist(), round(v, 4))
    return C, ex, sl, tested, len(P)
if __name__ == "__main__":
    C, ex, sl, t, n = run(); print("clashes", sum(C.values()), "of", t, "close pairs,", n, "parts"); [print("  ", c, k, ex[k]) for k, c in C.most_common(30)]; print("sleeves", dict(sl)); json.dump(dict(clashes=sum(C.values()), tested=t, parts=n, sleeves={f"{a} through {b}": v for (a, b), v in sl.items()}), open("docs/checks.json", "w"), indent=1)
