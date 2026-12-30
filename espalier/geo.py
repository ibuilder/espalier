"""Lean IFC writer. A shape is stored once and reused by mapping, so thirty floors of the same rack stay small. The project spine comes from Massing's scaffold."""
import math, uuid, json
import numpy as np, ifcopenshell, ifcopenshell.api, ifcopenshell.guid
from aec_data import ifc_scaffold
api = ifcopenshell.api.run; TAG = "Massing_Espalier"
COLOR = dict(stall="d8893a", slab="d9d4c6", core="cfc9b8", column="ece6d6", beam="d9d4c6", mat="a9a294", partition="f2eee2", panel="64904f", panel2="86a968", panel3="446f3d", spandrel="35523a", slot="ee4fa6", glass="a9d3df", mullion="4a5648", awning="1f3350", door="8a5a35", stair="c4bdac", lift="e4a13a", rack="c9ced0", crop="57a639", lamp="ff5fb0", crane="e4a13a", shelf="c98a4b", fish="3f8fb8", tank="5aa0b8",
    cooler="8fb3c4", chw="2a7fc4", nutrient="2fae8a", drain="8a6a3a", sprinkler="d8262c", power="e8b100", poe="8a4fd0", air="7cc3dc", fresh="3f6fd6", flue="8b8f90", gas="e06a1a", co2="9aa36a", equip="9fb0b4", engine="d06a2c", elec="5b6b8a", tower="b9c6c9", cond="1f5f73", well="1fa7b8",
    ground="a3bd80", road="7d7d7a", walk="cfc4ab", tree="4f8f3f", trunk="8a6a45", bed="7fae55", car="c94f3d", person="35506b", canopy="1f3350", sitepipe="2a7fc4", brick="b8623f", roof="cdd3c3", vine="3f8f34", fruit="d8412f", stone="cfc7b4", truck="f2efe6")
MATERIAL = dict(slab="Post-tensioned concrete", core="Reinforced concrete, 70 MPa", column="Reinforced concrete, 70 MPa", beam="Reinforced concrete", mat="Reinforced concrete", panel="Insulated metal panel, mineral wool core", panel2="Insulated metal panel, mineral wool core", panel3="Insulated metal panel, mineral wool core", slot="Laminated glass, triple", glass="Low-e double glass", awning="Photovoltaic laminate", canopy="Photovoltaic laminate", rack="Galvanized steel", crop="Living plants", partition="Washable insulated panel", brick="Terracotta rainscreen", chw="Steel, insulated", cond="Steel, painted", well="PVC and HDPE", nutrient="PVC, food grade", drain="Cast iron", sprinkler="Steel, schedule 10", air="Galvanized steel")
def nrm(v): v = np.array(v, float); return v/np.linalg.norm(v)
def basis(z, x=None):
    z = nrm(z)
    if x is None: x = (1, 0, 0) if abs(z[0]) < .9 else (0, 1, 0)
    x = np.array(x, float); x = nrm(x-z*(x@z)); return x, np.cross(z, x), z
def box(x0, y0, z0, x1, y1, z1): return ("ext", ("rect", round(x1-x0, 4), round(y1-y0, 4)), ((x0+x1)/2, (y0+y1)/2, z0), (0, 0, 1), z1-z0, (1, 0, 0))
def poly(pts, z0, z1, holes=()): return ("ext", ("poly", tuple(map(tuple, pts)), tuple(tuple(map(tuple, h)) for h in holes)), (0, 0, z0), (0, 0, 1), z1-z0, (1, 0, 0))
def prism(pts, o, d, L, x): return ("ext", ("poly", tuple(map(tuple, pts)), ()), tuple(o), tuple(d), L, tuple(x))      # pts in the plane whose x axis is x and normal is d
def tube(a, b, r): a, b = np.array(a, float), np.array(b, float); return ("ext", ("circ", round(r, 4)), tuple(a), tuple(b-a), float(np.linalg.norm(b-a)), None)
def cyl(x, y, z0, z1, r): return tube((x, y, z0), (x, y, z1), r)
def rectpts(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def cone(x, y, z0, z1, r, n=7):
    P = [(x+r*math.cos(2*math.pi*i/n), y+r*math.sin(2*math.pi*i/n), z0) for i in range(n)]+[(x, y, z1), (x, y, z0)]; F = [(i, (i+1) % n, n) for i in range(n)]+[((i+1) % n, i, n+1) for i in range(n)]; return ("mesh", tuple(P), tuple(F))
def blob(x, y, z, r, rz, n=8):
    P = [(x, y, z-rz)]; rings = [(-.5, .87), (.25, .97), (.75, .62)]
    for h, q in rings: P += [(x+r*q*math.cos(2*math.pi*i/n), y+r*q*math.sin(2*math.pi*i/n), z+rz*h) for i in range(n)]
    P.append((x, y, z+rz)); F = [(0, 1+(i+1) % n, 1+i) for i in range(n)]
    for k in range(2): a = 1+k*n; F += [q for i in range(n) for q in ((a+i, a+(i+1) % n, a+n+i), (a+(i+1) % n, a+n+(i+1) % n, a+n+i))]
    a = 1+2*n; F += [(a+i, a+(i+1) % n, len(P)-1) for i in range(n)]; return ("mesh", tuple(P), tuple(F))
class Model:
    def __init__(s, name):
        s.m, s.body, s.site, s.bld = ifc_scaffold.new_project(name); s.maps = {}; s.styles = {}; s.psets = {}; s.mats = {}; s.cont = {}; s.sys = {}; s.n = 0; s.recs = []; s.oh = None
        s.o3 = s.m.create_entity("IfcAxis2Placement3D", s.pt(0, 0, 0), s.dr(0, 0, 1), s.dr(1, 0, 0)); s.op = s.m.create_entity("IfcCartesianTransformationOperator3D", None, None, s.pt(0, 0, 0), 1.0, None); u = s.m.by_type("IfcUnitAssignment")[0]; u.Units = list(u.Units)
        for e in (s.site, s.bld): api("geometry.edit_object_placement", s.m, product=e, matrix=np.eye(4))
    def pt(s, *c): return s.m.create_entity("IfcCartesianPoint", tuple(round(float(x), 5) for x in c))
    def dr(s, *c): return s.m.create_entity("IfcDirection", tuple(round(float(x), 6) for x in c))
    def storey(s, name, z, long=None):
        st = api("root.create_entity", s.m, ifc_class="IfcBuildingStorey", name=name); st.Elevation = float(z); st.LongName = long; M = np.eye(4); M[2, 3] = z; api("aggregate.assign_object", s.m, products=[st], relating_object=s.bld); api("geometry.edit_object_placement", s.m, product=st, matrix=M); s.cont[st.id()] = (st, [], []); return st
    def solid(s, q):
        if q[0] == "mesh": return s.m.create_entity("IfcTriangulatedFaceSet", Coordinates=s.m.create_entity("IfcCartesianPointList3D", [tuple(round(float(v), 4 if len(q) > 3 else 3) for v in p) for p in q[1]]), Closed=len(q) < 4, CoordIndex=[tuple(int(i)+1 for i in f) for f in q[2]])
        _, prof, o, d, L, x = q; X, Y, Z = basis(d, x); ax2 = s.m.create_entity("IfcAxis2Placement2D", s.pt(0, 0), s.dr(1, 0))
        if prof[0] == "rect": P = s.m.create_entity("IfcRectangleProfileDef", "AREA", None, ax2, prof[1], prof[2])
        elif prof[0] == "circ": P = s.m.create_entity("IfcCircleProfileDef", "AREA", None, ax2, prof[1])
        else:
            pl = lambda p: s.m.create_entity("IfcPolyline", (lambda v: v+[v[0]])([s.pt(*c) for c in p])); P = s.m.create_entity("IfcArbitraryProfileDefWithVoids", "AREA", None, pl(prof[1]), [pl(h) for h in prof[2]]) if prof[2] else s.m.create_entity("IfcArbitraryClosedProfileDef", "AREA", None, pl(prof[1]))
        return s.m.create_entity("IfcExtrudedAreaSolid", P, s.m.create_entity("IfcAxis2Placement3D", s.pt(*o), s.dr(*Z), s.dr(*X)), s.dr(0, 0, 1), round(float(L), 5))
    def style(s, tag, color=None):
        h = color or COLOR.get(tag, "aaaaaa"); k = (h, tag in ("glass", "slot"))
        if k not in s.styles:
            rgb = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]; sh = s.m.create_entity("IfcSurfaceStyleShading", s.m.create_entity("IfcColourRgb", None, *rgb), .55 if tag == "glass" else .15 if tag == "slot" else 0.); s.styles[k] = s.m.create_entity("IfcSurfaceStyle", "Espalier "+h, "BOTH", [sh])
        return s.styles[k]
    def add(s, st, cls, name, solids, tag, color=None, at=(0, 0, 0), predef=None, system=None, load=None, **props):
        """at moves a shape that is already stored, so equal parts share one definition."""
        solids = tuple(solids) if isinstance(solids, list) else (solids,); key = (solids, tag, color)
        if key not in s.maps:
            it = [s.solid(q) for q in solids]; [s.m.create_entity("IfcStyledItem", i, [s.style(tag, color)], None) for i in it]; ty = "Tessellation" if any(q[0] == "mesh" for q in solids) else "SweptSolid"
            if any(q[0] == "mesh" for q in solids) and any(q[0] != "mesh" for q in solids): raise ValueError("mixed solids "+name)
            s.maps[key] = s.m.create_entity("IfcRepresentationMap", s.o3, s.m.create_entity("IfcShapeRepresentation", s.body, "Body", ty, it))
        rep = s.m.create_entity("IfcShapeRepresentation", s.body, "Body", "MappedRepresentation", [s.m.create_entity("IfcMappedItem", s.maps[key], s.op)])
        if s.oh is None: s.oh = next(iter(s.m.by_type("IfcOwnerHistory")), None)
        k = f"{st.Name}|{cls}|{name}"; s.guid = getattr(s, "guid", {}); s.guid[k] = s.guid.get(k, 0)+1; g = ifcopenshell.guid.compress(uuid.uuid5(uuid.UUID("5f6a1d0c-9a1e-4b52-8c7b-2d3c1e5a2027"), f"{k}|{s.guid[k]}").hex)
        el = s.m.create_entity(cls, GlobalId=g, Name=name, ObjectPlacement=s.m.create_entity("IfcLocalPlacement", st.ObjectPlacement, s.m.create_entity("IfcAxis2Placement3D", s.pt(*at), None, None)), Representation=s.m.create_entity("IfcProductDefinitionShape", None, None, [rep]))
        if predef: el.PredefinedType = predef
        s.cont[st.id()][2 if cls == "IfcSpace" else 1].append(el); pk = (tag, tuple(sorted(props.items())), system); s.psets.setdefault(pk, []).append(el)
        if system: s.sys.setdefault(system, []).append(el)
        if tag in MATERIAL: s.mats.setdefault(MATERIAL[tag], []).append(el)
        s.n += 1; return el
    def port(s, el, xyz, flow):
        p = s.m.create_entity("IfcDistributionPort", GlobalId=s.gid("port"), Name="Port", FlowDirection=flow, ObjectPlacement=s.m.create_entity("IfcLocalPlacement", el.ObjectPlacement, s.m.create_entity("IfcAxis2Placement3D", s.pt(*xyz), None, None))); s.nest = getattr(s, "nest", {}); s.nest.setdefault(el.id(), (el, []))[1].append(p); s.own = getattr(s, 'own', {}); s.own[p.id()] = el; return p
    def gid(s, k): s.gn = getattr(s, "gn", 0)+1; return ifcopenshell.guid.compress(uuid.uuid5(uuid.NAMESPACE_URL, f"espalier/{k}/{s.gn}").hex)
    def join(s, a, b):
        """One port takes one partner, so a header grows a new tap for every branch."""
        s.used = getattr(s, "used", set()); own = getattr(s, "own", {})
        for i, p in enumerate((a, b)):
            if p.id() in s.used:
                el = own[p.id()]; q = s.port(el, p.ObjectPlacement.RelativePlacement.Location.Coordinates, p.FlowDirection); (a, b) = (q, b) if i == 0 else (a, q)
        s.used |= {a.id(), b.id()}; s.m.create_entity("IfcRelConnectsPorts", GlobalId=s.gid("link"), RelatingPort=a, RelatedPort=b)
    def close(s, path, title):
        m = s.m; gid = lambda k: ifcopenshell.guid.compress(uuid.uuid5(uuid.NAMESPACE_URL, "espalier/"+k).hex)
        for i, (st, els, sp) in enumerate(s.cont.values()):
            if els: m.create_entity("IfcRelContainedInSpatialStructure", GlobalId=gid(f"c{i}"), RelatedElements=els, RelatingStructure=st)
            if sp: m.create_entity("IfcRelAggregates", GlobalId=gid(f"a{i}"), RelatingObject=st, RelatedObjects=sp)
        for i, ((tag, props, system), els) in enumerate(s.psets.items()):
            P = [m.create_entity("IfcPropertySingleValue", "Group", None, m.create_entity("IfcLabel", tag), None)]
            for k, v in props: P.append(m.create_entity("IfcPropertySingleValue", k, None, m.create_entity("IfcReal", float(v)) if isinstance(v, (int, float)) and not isinstance(v, bool) else m.create_entity("IfcLabel", str(v)), None))
            m.create_entity("IfcRelDefinesByProperties", GlobalId=gid(f"r{i}"), RelatedObjects=els, RelatingPropertyDefinition=m.create_entity("IfcPropertySet", GlobalId=gid(f"p{i}"), Name=TAG, HasProperties=P))
        STD = {}
        for (tag, props, system), els in s.psets.items():
            pr = dict(props)
            for e in els:
                for c, n in (("IfcSlab", "Pset_SlabCommon"), ("IfcWall", "Pset_WallCommon"), ("IfcColumn", "Pset_ColumnCommon"), ("IfcBeam", "Pset_BeamCommon"), ("IfcDoor", "Pset_DoorCommon")):
                    if e.is_a(c): STD.setdefault((n, c != "IfcDoor" and pr.get("LoadBearing") != "no" and tag not in ("partition", "brick"), pr.get("FireRating", "2 h" if c in ("IfcSlab", "IfcColumn") else "")), []).append(e)
        for i, ((n, lb, fr), els) in enumerate(STD.items()):
            P = ([m.create_entity("IfcPropertySingleValue", "LoadBearing", None, m.create_entity("IfcBoolean", lb), None)] if n != "Pset_DoorCommon" else [])+([m.create_entity("IfcPropertySingleValue", "FireRating", None, m.create_entity("IfcLabel", fr), None)] if fr else [])
            if P: m.create_entity("IfcRelDefinesByProperties", GlobalId=gid(f"sr{i}"), RelatedObjects=els, RelatingPropertyDefinition=m.create_entity("IfcPropertySet", GlobalId=gid(f"sp{i}"), Name=n, HasProperties=P))
        for i, (n, els) in enumerate(s.mats.items()): m.create_entity("IfcRelAssociatesMaterial", GlobalId=gid(f"m{i}"), RelatedObjects=els, RelatingMaterial=m.create_entity("IfcMaterial", n))
        KIND = {"Chilled water": "CHILLEDWATER", "Nutrient water": "USERDEFINED", "Drain and return": "DRAINAGE", "Sprinklers": "FIREPROTECTION", "Lighting power": "ELECTRICAL", "Data and PoE": "DATA", "Fresh air and CO2": "VENTILATION", "Water": "DOMESTICCOLDWATER", "Condenser water": "CONDENSERWATER", "Gas": "GAS", "Exhaust": "EXHAUST", "Heat": "HEATING"}
        for i, (n, els) in enumerate(s.sys.items()):
            y = m.create_entity("IfcDistributionSystem", GlobalId=gid(f"s{i}"), Name=n, PredefinedType=KIND.get(n, "NOTDEFINED"));
            if KIND.get(n) == "USERDEFINED": y.ObjectType = n
            m.create_entity("IfcRelAssignsToGroup", GlobalId=gid(f"g{i}"), RelatedObjects=els, RelatingGroup=y); m.create_entity("IfcRelServicesBuildings", GlobalId=gid(f"b{i}"), RelatingSystem=y, RelatedBuildings=[s.bld])
        for i, (el, ps) in enumerate(getattr(s, "nest", {}).values()): m.create_entity("IfcRelNests", GlobalId=gid(f"n{i}"), RelatingObject=el, RelatedObjects=ps)
        h = m.header if hasattr(m, "header") else m.wrapped_data.header; h.file_name.name = str(path).split("/")[-1]; h.file_name.time_stamp = "2026-12-30T00:00:00"; h.file_description.description = ("ViewDefinition [ReferenceView_V1.2]", title); m.write(str(path)); return s.n
