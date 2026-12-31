"""Draws the one-town building as IFC: steel barn, greenhouse, services and the land around it."""
import math, random
from .town import *; from .geo import *; from .model import wall, as_mesh_box; from . import farm as f, town as tw
class Town:
    def __init__(s):
        s.M = Model("Espalier Town"); s.G = s.M.storey("G Ground floor", 0, "ground"); s.R = s.M.storey("R Roof", EAVE, "roof"); s.S = s.M.storey("Site", 0, "site"); s.E = tw.energy(); s.barn(); s.rooms(); s.hall(); s.plant(); s.greenhouse(); s.site()
    def a(s, st, cls, name, solids, tag, **k): return s.M.add(st, cls, name, solids, tag, **k)
    def run_(s, name, pts, r, tag, system, st=None):
        """One pipe run through a list of points, joined end to end."""
        last = None
        for a, b in zip(pts, pts[1:]):
            el = s.a(st or s.G, "IfcPipeSegment", name, tube(a, b, r), tag, system=system); pa, pb = s.M.port(el, a, "SINK"), s.M.port(el, b, "SOURCE")
            if last: s.M.join(last, pa)
            last = pb
        return last
    # ------------------------------------------------ shell
    def barn(s):
        A = s.a; G = s.G; mid = (BY0+BY1)/2; L = BX1-BX0; slope = (RIDGE-EAVE)/(mid-BY0)
        A(G, "IfcSlab", "Barn floor, 200 mm concrete on insulation", box(BX0, BY0, -.2, BX1, BY1, 0), "slab", predef="BASESLAB", Thickness_mm=200); A(G, "IfcFooting", "Frame footings", [box(x-.8, y-.8, -1.2, x+.8, y+.8, -.2) for x in [BX0+.2]+[BX0+FRAME*i for i in range(1, 14)]+[BX1-.2] for y in (BY0+.3, BY1-.3)], "mat", predef="PAD_FOOTING")
        for i in range(15):
            x = min(max(BX0+FRAME*i, BX0+.2), BX1-.2); A(G, "IfcColumn", "Steel frame column", [box(-.15, -.3, 0, .15, .3, EAVE-.6)], "beam", color="b8433a", at=(x, BY0+.3, 0), Section="W24x55"); A(G, "IfcColumn", "Steel frame column", [box(-.15, -.3, 0, .15, .3, EAVE-.6)], "beam", color="b8433a", at=(x, BY1-.3, 0), Section="W24x55")
            for y0, y1, za, zb in ((BY0, mid, EAVE, RIDGE), (mid, BY1, RIDGE, EAVE)): A(s.R, "IfcBeam", "Steel rafter", ("ext", ("poly", ((y0, za-.62-EAVE), (y1, zb-.62-EAVE), (y1, zb-.02-EAVE), (y0, za-.02-EAVE)), ()), (x-.12, 0, 0), (1, 0, 0), .24, (0, 1, 0)), "beam", color="b8433a", Section="W24x55")
        for j, (y0, y1, za, zb) in enumerate(((BY0-.35, mid, EAVE-.035, RIDGE), (mid, BY1+.35, RIDGE, EAVE-.035))): A(s.R, "IfcRoof", "Insulated roof panel", ("ext", ("poly", ((y0, za-EAVE), (y1, zb-EAVE), (y1, zb+.15-EAVE), (y0, za+.15-EAVE)), ()), (BX0-.4, 0, 0), (1, 0, 0), L+.8, (0, 1, 0)), "roof", U=.14)
        A(s.R, "IfcSolarDevice", "Solar panels, south slope", ("ext", ("poly", ((BY0+.4, .16+.4*slope+.06), (mid-.6, RIDGE-EAVE+.10-.6*slope+.12), (mid-.6, RIDGE-EAVE+.15-.6*slope+.12), (BY0+.4, .16+.4*slope+.11)), ()), (BX0+4.2, 0, 0), (1, 0, 0), L*.9, (0, 1, 0)), "awning", predef="SOLARPANEL", kWp=round(BARN_M2/2*.90*.215))
        dk = [(8.0, 3.0, 2.7, 0), (22.5, 1.2, 2.2, 0), (31.5, 3.0, 3.0, 0), (72.5, 1.2, 2.2, 0)]; nd = [(4.0, 6.0, 3.0, .9), (12.0, 6.0, 3.0, .9), (23.0, 1.2, 2.2, 0), (30.5, 3.0, 3.6, 0), (36.0, 3.0, 3.6, 0), (76.0, 3.0, 3.6, 0), (82.0, 1.2, 2.2, 0)]
        A(G, "IfcWall", "South wall, insulated panel", wall(BX0, BY0-.08, BX1, BY0-.08, .16, EAVE, dk), "panel", LoadBearing="no"); A(G, "IfcWall", "North wall, insulated panel", wall(BX0, BY1+.08, BX1, BY1+.08, .16, EAVE, nd), "panel", LoadBearing="no"); A(G, "IfcWall", "East wall, insulated panel", wall(BX1+.08, BY0-.16, BX1+.08, BY1+.16, .16, EAVE), "panel2", LoadBearing="no")
        A(G, "IfcWall", "Market front, brick base", wall(BX0-.08, BY0-.16, BX0-.08, BY1+.16, .16, 1.0, [(10.6, 4.0, 1.0, 0)]), "brick", LoadBearing="no"); A(G, "IfcPlate", "Market front glass", wall(BX0-.08, BY0+.1, BX0-.08, BY1-.1, .06, 0, []) or [box(-.11, BY0+.1, 1.0, -.05, 73.5, 4.6), box(-.11, 77.6, 1.0, -.05, BY1-.1, 4.6), box(-.11, 73.5, 2.6, -.05, 77.6, 4.6)], "glass"); A(G, "IfcWall", "Market front, upper wall", box(-.16, BY0-.16, 4.6, 0, BY1+.16, EAVE), "panel3", LoadBearing="no")
        for x0, w, z0, h, y, n in [(4.0, 6.0, .9, 3.0, BY1+.05, "Market window"), (12.0, 6.0, .9, 3.0, BY1+.05, "Market window")]: A(G, "IfcWindow", n, box(x0-w/2, y, z0, x0+w/2, y+.06, z0+h), "glass")
        for x, w, h, y, n in [(31.5, 3, 3, BY0-.11, "Greenhouse door"), (22.5, 1.2, 2.2, BY0-.11, "Exit door"), (72.5, 1.2, 2.2, BY0-.11, "Exit door"), (8.0, 3, 2.7, BY0-.11, "Garden door"), (30.5, 3, 3.6, BY1+.05, "Dock door"), (36, 3, 3.6, BY1+.05, "Dock door"), (23, 1.2, 2.2, BY1+.05, "Staff door"), (76, 3, 3.6, BY1+.05, "Plant room door"), (82, 1.2, 2.2, BY1+.05, "Exit door")]: A(G, "IfcDoor", n, box(x-w/2+.03, y, 0, x+w/2-.03, y+.06, h-.03), "door")
        for n, x, tg in (("Market gable", BX0-.16, "panel3"), ("East gable", BX1, "panel2")): A(s.R, "IfcWall", n, ("ext", ("poly", ((BY0-.16, 0), (BY1+.16, 0), (mid, RIDGE-EAVE)), ()), (x, 0, 0), (1, 0, 0), .16, (0, 1, 0)), tg, LoadBearing="no")
        A(G, "IfcDoor", "Market doors", box(-.11, 73.55, 0, -.05, 77.55, 2.55), "glass")
        A(G, "IfcRoof", "Market porch roof", box(-5, BY0-.4, 3.5, -.2, BY1+.4, 3.72), "stall", color="c98a4b"); A(G, "IfcColumn", "Porch post, timber", [box(-4.8, y-.12, 0, -4.56, y+.12, 3.5) for y in (65.2, 69.4, 73.4, 77.6, 81.6, 85.8)], "stall", color="a8703c")
    def rooms(s):
        A = s.a; G = s.G; H = 6.8
        for i, (n, x0, y0, x1, y1) in enumerate(ROOMS): A(G, "IfcSpace", n, box(x0+.2, y0+.2, .02, x1-.2, y1-.2, H-.3), "space", Number=f"G-{i+1:02d}", Area_m2=round((x1-x0)*(y1-y0), 1))
        P = lambda n, *w: A(G, "IfcWall", n, wall(*w), "partition", LoadBearing="no")
        P("Room wall", 18, 65.7, 18, 85.3, .15, H, [(6, 2.0, 2.4, 0)]); P("Room wall", 27, 65.7, 27, 85.3, .15, H, [(4, 1.2, 2.2, 0), (17.5, 1.2, 2.2, 0)]); P("Clean room wall", 39, 65.7, 39, 85.3, .2, H, [(9.8, 2.4, 2.8, 0)]); P("Clean room wall", 69, 65.7, 69, 85.3, .2, H, [(3.0, 1.6, 2.4, 0), (15.0, 1.6, 2.4, 0)])
        P("Room wall", 18.1, 75.5, 26.9, 75.5, .12, 3.6, [(4, 1.0, 2.2, 0)]); P("Room wall", 18.1, 80.5, 26.9, 80.5, .12, 3.6, []); P("Cold store wall", 27.1, 79, 38.9, 79, .2, 4.2, [(6, 2.4, 2.8, 0)]); P("Room wall", 69.1, 75.5, 83.7, 75.5, .15, H, [(3.5, 1.6, 2.4, 0), (11.5, 1.6, 2.4, 0)]); P("Room wall", 76.5, 65.7, 76.5, 75.4, .15, H, [])
        A(G, "IfcCovering", "Washable ceiling, growing hall", box(39.1, 65.62, 6.80, 68.9, 85.38, 6.86), "partition", color="eef1e6", predef="CEILING"); A(G, "IfcCovering", "Cold store ceiling", box(27.1, 79.1, 4.2, 38.9, 85.6, 4.4), "partition", color="eef1e6", predef="CEILING")
        for i in range(6): A(G, "IfcFurniture", "Market stall", [box(0, 0, 0, 2.6, 1.1, .9), box(0, 0, .9, .08, .08, 2.3), box(2.52, 0, .9, 2.6, .08, 2.3), box(-.1, -.1, 2.3, 2.7, 1.2, 2.4)], "stall", color=("e6c04a", "d8893a", "c94f3d")[i % 3], at=(2.2+(i % 2)*4.2, 68.0+(i//2)*3.4, 0))
        for i in range(4): A(G, "IfcFurniture", "Shop shelves", box(0, 0, 0, 1.0, 6.0, 1.9), "shelf", at=(11.0+i*1.75-(.2 if i == 3 else 0), 78.2, 0))
        A(G, "IfcFurniture", "Shop counter", box(3.0, 80.6, 0, 8.4, 81.4, 1.0), "stall", color="8a5a35")
        for i in range(3): A(G, "IfcFurniture", "Teaching kitchen bench", box(20.2, 67.4+2.5*i, 0, 25.2, 68.4+2.5*i, .92), "shelf")
        for i in range(3): A(G, "IfcFurniture", "Pantry shelves", box(19.2+2.4*i, 76.2, 0, 20.0+2.4*i, 79.6, 1.9), "shelf")
        A(G, "IfcFurniture", "Packing line", box(29, 67.2, .4, 37, 68.4, 1.3), "equip"); A(G, "IfcFurniture", "Wash and dry table", box(29, 71.4, .4, 34, 72.6, 1.2), "equip")
        for i in range(3): A(G, "IfcFurniture", "Cold store shelves", box(28.2+3.2*i, 80.2, 0, 29.4+3.2*i, 83.2, 3.2), "shelf")
        for i in range(3):
            A(G, "IfcFurniture", "Seedling rack, five shelves", [box(0, 0, .3+.6*t, 1.3, 7.2, .35+.6*t) for t in range(5)]+[box(q, r, 0, q+.06, r+.06, 3.0) for q in (0, 1.24) for r in (0, 7.14)], "rack", at=(70.0+2.15*i, 67.0, 0)); A(G, "IfcBuildingElementProxy", "Seedlings", [box(.05, .1, .35+.6*t, 1.25, 7.1, .42+.6*t) for t in range(5)], "crop", color="9ad27a", at=(70.0+2.15*i, 67.0, 0))
        for i in range(2): A(G, "IfcFurniture", "Mushroom rack, four shelves", [box(0, 0, .3+.75*t, 1.5, 9.0, .36+.75*t) for t in range(4)]+[box(q, r, 0, q+.06, r+.06, 3.1) for q in (0, 1.44) for r in (0, 8.94)], "rack", at=(77.6+3.0*i, 66.2, 0)); A(G, "IfcBuildingElementProxy", "Mushroom blocks", [box(.1, .15, .36+.75*t, 1.4, 8.85, .62+.75*t) for t in range(4)], "crop", color="d9c9ae", at=(77.6+3.0*i, 66.2, 0))
    # ------------------------------------------------ growing hall
    def hall(s):
        A = s.a; G = s.G; Zt = Z0+TIERS*TIER_H; S = tw.surfaces(); wm = f.lamp_w("greens")
        for i, (a, b) in enumerate(ROWS):
            xs = [RX0+(RX1-RX0)*j/6 for j in range(7)]; herb = i == 5
            A(G, "IfcFurniture", f"Growing rack {i+1}, {TIERS} shelves", [box(RX0, a, Z0+t*TIER_H, RX1, b, Z0+t*TIER_H+.05) for t in range(TIERS)]+[box(x-.04, y-.04, 0, x+.04, y+.04, Zt) for x in xs for y in (a+.05, b-.05)], "rack", Tiers=TIERS, GrowingArea_m2=round((b-a)*(RX1-RX0)*TIERS*.95, 1))
            A(G, "IfcLightFixture", f"Grow lamps, rack {i+1}", [box(RX0+.1, a+(b-a)*q-.05, Z0+(t+1)*TIER_H-.045, RX1-.1, a+(b-a)*q+.05, Z0+(t+1)*TIER_H-.01) for t in range(TIERS) for q in (.25, .75)], "lamp", predef="DIRECTIONSOURCE", system="Lighting power", Watts=round(wm*(b-a)*(RX1-RX0)*TIERS*.95))
            tb = lambda t: [box(RX0+.05, a+.05, Z0+t*TIER_H+.05, RX1-.05, b-.05, Z0+t*TIER_H+.27)]
            if herb: A(G, "IfcBuildingElementProxy", "Herbs, rack 6", [q for t in range(4) for q in tb(t)], "crop", color="3f8f3a"); A(G, "IfcBuildingElementProxy", "Leafy greens, rack 6", [q for t in range(4, TIERS) for q in tb(t)], "crop", color="6cbf3f")
            else: A(G, "IfcBuildingElementProxy", f"Leafy greens, rack {i+1}", [q for t in range(TIERS) for q in tb(t)], "crop", color="6cbf3f")
        for i in (1, 3, 5): y = BY0+.25+AISLE/2+i*(ROW_W+AISLE); x = 46+7*i/2; A(G, "IfcTransportElement", "Picking lift, one person", [box(x, y-.4, .1, x+1.6, y+.4, .5), box(x+.6, y-.12, .5, x+.9, y+.12, 2.2), box(x, y-.4, 2.2, x+1.6, y+.4, 2.3)], "crane", predef="LIFTINGGEAR")
        for x, w in ((39.35, "west"), (67.75, "east")):
            for a, b in ROWS: A(G, "IfcUnitaryEquipment", f"Cooling and drying unit, {w} end", box(0, 0, 0, .9, 1.4, 1.9), "cooler", at=(x, a+.1, 4.0), predef="AIRCONDITIONINGUNIT", system="Chilled water", Cooling_kW=round(s.E["cooling_kw"]/12))
        for n, z, y, r in (("Chilled water supply", 6.10, 84.3, .05), ("Chilled water return", 6.32, 84.6, .05)):
            s.run_(n, [(72.0 if "supply" in n else 72.4, y, 2.6), (72.0 if "supply" in n else 72.4, y, z), (68.80, y, z), (68.80, 66.6, z)], r, "chw", "Chilled water"); s.run_(n+", west", [(68.80, y+.0, z), (39.25+.0, y, z), (39.25, 66.6, z)], r, "chw", "Chilled water")
        s.run_("Nutrient supply", [(74.6, 82.6, 2.2), (74.6, 82.6, 5.98), (67.6, 82.6, 5.98)], .035, "nutrient", "Nutrient water"); s.run_("Nutrient supply header", [(67.6, 84.0, 5.98), (67.6, 66.9, 5.98)], .035, "nutrient", "Nutrient water"); s.run_("Nutrient return header", [(67.6, 66.9, .12), (67.6, 83.4, .12), (74.0, 83.4, .12)], .05, "drain", "Drain and return")
        for i, (a, b) in enumerate(ROWS): y = (a+b)/2; s.run_(f"Shelf feed, rack {i+1}", [(67.6, y, 5.98), (67.6, y, Z0+.1)], .018, "nutrient", "Nutrient water"); s.run_(f"Shelf drain, rack {i+1}", [(67.62, y+.3, 5.8), (67.62, y+.3, .2)], .025, "drain", "Drain and return")
        s.run_("Sprinkler main", [(82.6, 84.9, .3), (82.6, 84.9, 6.62), (68.3, 84.9, 6.62), (68.3, 66.2, 6.62)], .05, "sprinkler", "Sprinklers"); 
        for y in [BY0+.25+AISLE/2+i*(ROW_W+AISLE) for i in range(7)]:
            s.run_("Sprinkler branch", [(68.3, y, 6.62), (39.7, y, 6.62)], .02, "sprinkler", "Sprinklers")
            for x in range(41, 68, 3): A(G, "IfcFireSuppressionTerminal", "Sprinkler head", cyl(0, 0, -.09, -.02, .035), "sprinkler", at=(x, y, 6.62), predef="SPRINKLER", system="Sprinklers")
        for i, (a, b) in enumerate(ROWS):
            for t in (3, 7): s.run_(f"In-rack sprinkler line, rack {i+1}", [(RX0, (a+b)/2, Z0+t*TIER_H-.09), (RX1, (a+b)/2, Z0+t*TIER_H-.09)], .017, "sprinkler", "Sprinklers")
        for y in (71.4, 80.8): A(G, "IfcCableCarrierSegment", "Lamp power rail, 480 V", box(40.5, y-.07, 6.42, 70.2, y+.07, 6.54), "power", predef="CABLETRUNKINGSEGMENT", system="Lighting power", Amps=250, Volts=480)
        A(G, "IfcCableCarrierSegment", "Data and PoE tray", box(3, 75.75, 6.42, 70.2, 76.0, 6.50), "poe", predef="CABLETRAYSEGMENT", system="Data and PoE")
        for x in range(43, 67, 6):
            for y in (69.1, 78.6): A(G, "IfcSensor", "Climate and camera node, PoE", box(-.08, -.08, -.3, .08, .08, -.18), "poe", at=(x, y, 6.5), predef="USERDEFINED", system="Data and PoE", Watts=15)
        A(G, "IfcDuctSegment", "Fresh air and CO2 duct", [box(39.9, 73.75, 6.12, 67.2, 74.35, 6.36), box(66.6, 73.75, 6.36, 67.2, 74.35, 6.78)], "air", system="Fresh air and CO2", Flow_Ls=250)
    def plant(s):
        A = s.a; G = s.G
        for i in range(3): A(G, "IfcChiller", f"Heat-recovery chiller {i+1}", box(0, 0, 0, 1.2, 2.2, 1.9), "equip", at=(70.0+1.7*i, 80.8 if i else 77.6, 0), system="Chilled water", Cooling_kW=round(s.E["cooling_kw"]/2), Note="Two run, one spare")
        for i in range(2): A(G, "IfcTank", "Nutrient tank", cyl(0, 0, 0, 2.1, .95), "tank", at=(76.4+2.2*i, 82.4, 0), system="Nutrient water", Volume_m3=5.9)
        A(G, "IfcFilter", "Water cleaning and UV", box(75.6, 77.2, 0, 78.2, 78.2, 1.9), "equip", system="Nutrient water"); A(G, "IfcTank", "Warm water store", cyl(0, 0, 0, 3.6, .9), "gas", color="d98a5a", at=(80.6, 77.6, 0), system="Heat", Volume_m3=9.2); A(G, "IfcBoiler", "Backup boiler", box(82.2, 79.4, 0, 83.4, 80.6, 1.8), "equip", system="Heat", Note="For cold snaps and power cuts"); A(G, "IfcElectricDistributionBoard", "Main switchboard", box(70.0, 76.0, 0, 74.4, 76.7, 2.2), "elec", system="Lighting power", Amps=1600)
        s.run_("Warm water main to greenhouse", [(80.6, 77.6, 3.75), (80.6, 77.6, 5.6), (76.1, 77.6, 5.6), (76.1, 64.5, 5.6), (76.1, 64.5, .45), (76.1, 62.9, .45), (1.0, 62.9, .45)], .06, "gas", "Heat"); s.run_("Nutrient main to greenhouse", [(76.4, 81.2, 5.3), (75.7, 81.2, 5.3), (75.7, 64.6, 5.3), (75.7, 64.6, .75), (75.7, 63.3, .75), (1.0, 63.3, .75)], .045, "nutrient", "Nutrient water")
        s.run_("Rain water in", [(91, 70.6, .6), (91, 69.6, .6), (84.7, 69.6, .6), (84.7, 78.9, .6), (77.0, 78.9, .6)], .05, "fresh", "Water")
    # ------------------------------------------------ greenhouse
    def greenhouse(s):
        A = s.a; G = s.G; w = (GX1-GX0)/BAYS; e, r = 5.0, 6.7; glass = []
        A(G, "IfcSlab", "Greenhouse floor, concrete paths and ground cover", box(GX0, GY0, -.12, GX1, GY1, 0), "walk", predef="BASESLAB")
        for b in range(BAYS):
            x = GX0+b*w
            for a, za, c, zc in ((0, e, w/2, r), (w/2, r, w, e)): glass.append(("ext", ("poly", ((a, za), (c, zc), (c, zc+.05), (a, za+.05)), ()), (x, GY1, 0), (0, -1, 0), GY1-GY0, (1, 0, 0)))
        A(G, "IfcPlate", "Greenhouse roof glass, diffuse low-iron", glass, "glass", U=2.7, LightThrough=.78); A(G, "IfcPlate", "Greenhouse side glass", poly(rectpts(GX0-.05, GY0-.05, GX1+.05, GY1+.05), .3, e, [rectpts(GX0, GY0, GX1, GY1)]), "glass", U=2.7)
        ys = [GY0+8*i for i in range(9)]; A(G, "IfcMember", "Greenhouse frame", [box(GX0+b*w-.06, y-.06, 0, GX0+b*w+.06, y+.06, e) for b in range(BAYS+1) for y in ys]+[box(GX0+b*w-.1, GY0, e-.12, GX0+b*w+.1, GY1, e) for b in range(BAYS+1)], "column"); A(G, "IfcWall", "Greenhouse curb", [box(GX0-.1, GY0-.1, 0, GX1+.1, GY0, .3), box(GX0-.1, GY1, 0, 30.0, GY1+.1, .3), box(33.0, GY1, 0, GX1+.1, GY1+.1, .3)], "slab"); n = 50; t = tw.surfaces(); cut = round(n*t["tomato"]/(t["tomato"]+t["pepcuc"]))
        for i in range(n): x = GX0+w*(i//5)+.9+1.65*(i % 5); crop = "Tomato row" if i < cut else "Pepper row" if i < cut+15 else "Cucumber row"; A(G, "IfcBuildingElementProxy", crop, [box(-.25, GY0+2.0, .8, .25, GY1-4.2, 3.2)], "vine", color="3f8f34" if i < cut else "5aa045" if i < cut+15 else "78b04f", at=(x, 0, 0)); A(G, "IfcFurniture", "Vine gutter", box(-.15, GY0+1.8, .55, .15, GY1-4.0, .7), "rack", at=(x, 0, 0))
        A(G, "IfcLightFixture", "Greenhouse lamps, winter only", [box(GX0+2.62+3.28*i, GY0+2, 4.1, GX0+2.77+3.28*i, GY1-4, 4.2) for i in range(25)], "lamp", predef="DIRECTIONSOURCE", system="Lighting power")
        A(G, "IfcBuildingElementProxy", "Glazed link to the barn", [box(29.8, GY1, 0, 30.0, BY0-.16, 3.2), box(33.0, GY1, 0, 33.2, BY0-.16, 3.2), box(29.8, GY1, 3.2, 33.2, BY0-.16, 3.3)], "glass")
    # ------------------------------------------------ land
    def site(s):
        A = s.a; st = s.S; X0, X1, Y0, Y1 = (SITE[k] for k in ("x0", "x1", "y0", "y1")); A(st, "IfcGeographicElement", "Ground", poly(rectpts(X0-14, Y0-8, X1+8, Y1+8), -.9, -.25, [rectpts(-1, -1, 85, 87)]), "ground", predef="TERRAIN")
        rd = lambda n, *b: A(st, "IfcCivilElement", n, box(b[0], b[1], -.25, b[2], b[3], -.12), "road"); rd("Street", X0-14, Y0-8, X0-4, Y1+8); rd("Truck lane", X0-4, 92.5, 93, 99.5); rd("Dock apron", 27, 87.0, 41, 92.5); rd("Parking lot", -32, 60, -9.5, 90)
        A(st, "IfcCivilElement", "Parking entrance", box(X0-4, 72, -.25, -32, 78, -.12), "road"); A(st, "IfcCivilElement", "Sidewalk", box(X0-4, Y0-8, -.25, X0-1.6, 72, -.1), "walk"); A(st, "IfcCivilElement", "Market terrace", box(-9.5, 60, -.25, -.2, 90, -.05), "walk"); A(st, "IfcCivilElement", "Garden path", [box(-34, 55.5, -.25, -2, 57.5, -.1), box(-19, 1, -.25, -17, 55.5, -.1)], "walk")
        for x0, x1 in ((-31.5, -26.5), (-15.5, -10.5)):
            A(st, "IfcSolarDevice", "Solar parking canopy", ("ext", ("poly", ((x0-.1, 3.0), (x1+.1, 3.5), (x1+.1, 3.6), (x0-.1, 3.1)), ()), (0, 86, 0), (0, -1, 0), 25, (1, 0, 0)), "canopy", predef="SOLARPANEL"); A(st, "IfcMember", "Canopy posts", [box((x0+x1)/2-.12, y, -.2, (x0+x1)/2+.12, y+.24, 3.05) for y in (62.5, 69, 75.5, 84)], "mullion")
            for i in range(8):
                if (i*5+int(-x0)) % 4: A(st, "IfcBuildingElementProxy", "Car", [box(0, 0, .15, 4.4, 1.8, .85), box(1.0, .1, .85, 3.4, 1.7, 1.45)], "car", color=("c94f3d", "e8e4da", "4a6b8a", "2f3436", "9aa7a0")[i % 5], at=(x0+.3, 61.6+3.0*i, -.12))
        for i in range(9):
            for j in range(2): A(st, "IfcGeographicElement", "Strawberry bed, teaching garden", box(0, 0, -.25, 12, 2.6, .35), "bed", color="7fae55" if (i+j) % 3 else "b8483f", at=(-32.5+16*j if j == 0 else -15.5, 3.5+5.6*i, 0))
        A(st, "IfcTank", "Rain tank, steel", cyl(0, 0, -.2, 5.8, 5.0), "tank", at=(91, 76, 0), system="Water", Volume_m3=TANK); A(st, "IfcTransformer", "Utility transformer", box(89, 88, -.2, 91.2, 90, 2.0), "elec", system="Lighting power", kVA=1500); A(st, "IfcElectricGenerator", "Safety generator", box(92.4, 87.6, -.2, 95.8, 89.4, 2.1), "engine", system="Lighting power", kW=250)
        s.run_("Water main, 4 in", [(X0-9, 58.8, -1.4), (17.0, 58.8, -1.4) if False else (-6, 58.8, -1.4)], .06, "fresh", "Water", st); s.run_("Sewer, 6 in", [(-3, 88.4, -1.6), (X0-9, 88.4, -2.1)], .08, "drain", "Drain and return", st); s.run_("Electric service", [(X0-9, 101.5, -1.0), (90, 101.5, -1.0), (90, 90.4, -1.0)], .1, "power", "Lighting power", st)
        A(st, "IfcBuildingElementProxy", "Delivery truck", [box(0, 0, .9, 2.4, 6.2, 3.4), box(.1, 6.3, .5, 2.3, 8.0, 2.7)], "truck", at=(29.3, 87.3, -.12)) if False else A(st, "IfcBuildingElementProxy", "Delivery truck", [box(0, 0, .9, 2.4, 4.2, 3.2), box(.1, 4.3, .5, 2.3, 5.9, 2.5)], "truck", at=(29.3, 86.6, -.12))
        rng = random.Random(7); T_ = [(X0-1+0, Y0+4+9*i) for i in range(8)]+[(X0+8+10*i, Y0+3) for i in range(13)]+[(X1-2.5, Y0+8+10*i) for i in range(8)]+[(X0+10+10.5*i, Y1-1.5) for i in range(12)]+[(-6.5, 62.5+0), (-6.5, 88)]
        for x, y in T_: r = rng.uniform(1.5, 2.3); q = rng.uniform(.85, 1.1); A(st, "IfcGeographicElement", "Tree", [blob(0, 0, 4.2*q, r, 2.0*q), ("mesh",)+as_mesh_box(-.12, -.12, -.25, .12, .12, 2.7*q)], "tree", color=("4f8f3f", "6aa84a", "3f7d3a")[int(r*10) % 3], at=(round(x, 2), round(y, 2), 0))
        A(st, "IfcGeographicElement", "Rain garden", box(-24, -9.5, -.3, 82, -4.5, -.16), "bed", color="6f9f5a")
        for i in range(16): x, y = rng.uniform(-8.5, -1.2), rng.uniform(62, 88); A(st, "IfcBuildingElementProxy", "Person, for scale", [box(-.2, -.12, 0, .2, .12, 1.45), box(-.11, -.11, 1.47, .11, .11, 1.72)], "person", color=("35506b", "a8442f", "d8a23a", "5b7f4a", "e8e4da")[i % 5], at=(round(x, 2), round(y, 2), -.05))
if __name__ == "__main__": print(Town().M.close("docs/ifc/espalier-town.ifc", "Espalier Town, a farm for one town"))
