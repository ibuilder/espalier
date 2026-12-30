"""Writes the IFC models: the whole tower, and a showroom of every crop at five ages."""
import time, json, collections, pathlib
from espalier import model as md, showroom
if __name__ == "__main__":
    print("crops", showroom.build("docs/ifc/espalier-crops.ifc")); t = time.time(); T = md.Tower(); n = T.M.close("docs/ifc/espalier-tower.ifc", "Espalier tower, concept design"); C = collections.Counter(e.is_a() for e in T.M.m.by_type("IfcElement")); S = collections.Counter(k for k, v in T.M.sys.items() for _ in v)
    json.dump(dict(elements=len(T.M.m.by_type("IfcElement")), classes=dict(C), systems=dict(S), spaces=len(T.M.m.by_type("IfcSpace")), storeys=len(T.M.m.by_type("IfcBuildingStorey"))), open("docs/build.json", "w"), indent=1); print(n, round(time.time()-t, 1), "s", pathlib.Path("docs/ifc/espalier-tower.ifc").stat().st_size/1e6, "MB", dict(C.most_common(12)))
