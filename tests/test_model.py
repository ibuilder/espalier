"""Checks on the IFC file: schema, Massing's rules, floor count and collisions."""
import sys, pathlib; sys.path[:0] = [".", "tests"]
import ifcopenshell, ifcopenshell.validate as v, pytest
from espalier import program as p
M = ifcopenshell.open("docs/ifc/espalier-tower.ifc")
def test_schema(): l = v.json_logger(); v.validate(M, l); assert not l.statements, l.statements[:2]
def test_massing_rules():
    from aec_data import validate as mv
    assert mv.validate(M)["status"] == "pass"
def test_storeys(): assert len(M.by_type("IfcBuildingStorey")) == len(p.levels())+1 and p.height() == 151 and p.modules() == 30
def test_growing_surface():
    import ifcopenshell.util.element as ue
    from espalier import farm as f
    got = sum(ue.get_psets(e)["Massing_Espalier"]["GrowingArea_m2"] for e in M.by_type("IfcFurniture") if "Growing rack" in e.Name); want = sum(n*f.surface(k) for k, n in f.floors().items() if k not in ("tomato", "pepcuc")); assert abs(got/want-1) < .01
def test_collisions():
    import clash
    C, ex, sl, t, n = clash.run(); assert not C, C
def test_crops_file():
    from espalier import crops as c
    m = ifcopenshell.open("docs/ifc/espalier-crops.ifc"); l = v.json_logger(); v.validate(m, l); assert not l.statements, l.statements[:2]; N = {e.Name.split(", day")[0] for e in m.by_type("IfcGeographicElement")}; assert N == {q["name"] for q in c.C.values()}
def test_town_file():
    import clash, ifcopenshell.util.element as ue
    from aec_data import validate as mv
    from espalier import town as t
    m = ifcopenshell.open("docs/ifc/espalier-town.ifc"); l = v.json_logger(); v.validate(m, l); assert not l.statements, l.statements[:2]; assert mv.validate(m)["status"] == "pass"
    C, ex, *_ = clash.run("docs/ifc/espalier-town.ifc"); assert not C, C; assert abs(sum(ue.get_psets(e)["Massing_Espalier"]["GrowingArea_m2"] for e in m.by_type("IfcFurniture") if "Growing rack" in e.Name)/t.RACK_M2-1) < .01
