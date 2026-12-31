"""IFC to one compact file for the 3D page. Parts on the same floor with the same kind and colour become one mesh."""
import ifcopenshell, ifcopenshell.geom as G, ifcopenshell.util.element as ue, numpy as np, json, base64, collections, sys
NAME = sys.argv[1] if len(sys.argv) > 1 else "tower"; S = 100.; OFF = np.array((30., 0., 70.))
def style(e):
    q = [e.Representation]
    for r in e.Representation.Representations:
        for it in r.Items:
            for i in (it.MappingSource.MappedRepresentation.Items if it.is_a("IfcMappedItem") else (it,)):
                for s in i.StyledByItem or ():
                    for a in s.Styles:
                        c = a.Styles[0].SurfaceColour; return "%02x%02x%02x" % tuple(round(v*255) for v in (c.Red, c.Green, c.Blue))
    return "cccccc"
m = ifcopenshell.open(f"docs/ifc/espalier-{NAME}.ifc"); st = G.settings(); st.set("use-world-coords", True); st.set("mesher-linear-deflection", .05); st.set("mesher-angular-deflection", .9)
els = [e for e in m.by_type("IfcElement") if e.Representation]; it = G.iterator(st, m, 2, include=els); it.initialize(); M = collections.defaultdict(list); names = collections.defaultdict(collections.Counter)
while True:
    s = it.get(); e = m.by_guid(s.guid); g = ue.get_psets(e)["Massing_Espalier"]["Group"]; k = (ue.get_container(e).Name.split()[0], g, style(e))
    if g != "mat": M[k].append((np.array(s.geometry.verts).reshape(-1, 3), np.array(s.geometry.faces).reshape(-1, 3))); names[k][e.Name.split(",")[0]] += 1
    if not it.next(): break
E, vb, ib = [], [], []; nv = ni = 0
for k, L in sorted(M.items()):
    i = 0
    while i < len(L):
        V, F, n = [], [], 0
        while i < len(L) and (n+len(L[i][0]) < 65000 or n == 0): V.append(L[i][0]); F.append(L[i][1]+n); n += len(L[i][0]); i += 1
        q = np.round((np.concatenate(V)-OFF)*S).astype(np.int32); q, inv = np.unique(q, axis=0, return_inverse=True); f = inv.reshape(-1)[np.concatenate(F)]; f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
        assert abs(q).max() < 32767; vb.append(q.astype(np.int16).tobytes()); ib.append(f.astype(np.uint16).tobytes()); E.append([*k, len(L), names[k].most_common(1)[0][0], nv, len(q), ni, f.size]); nv += len(q); ni += f.size
LV = [[x.Name.split()[0], " ".join(x.Name.split()[1:]), x.Elevation, x.LongName] for x in m.by_type("IfcBuildingStorey")]
d = dict(scale=S, off=OFF.tolist(), levels=LV, E=E, V=base64.b64encode(b"".join(vb)).decode(), I=base64.b64encode(b"".join(ib)).decode()); open("docs/model.json" if NAME == "tower" else f"docs/{NAME}.json", "w").write(json.dumps(d, separators=(",", ":"))); print(len(E), "meshes", nv, "verts", ni//3, "tris", round(len(json.dumps(d))/1e6, 1), "MB")
