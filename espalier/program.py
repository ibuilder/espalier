"""What the building is: site, size, floors and rooms. Change this file first; everything else follows from it."""
import os
SF = 10.7639
EXTRA = int(os.environ.get("ESP_EXTRA", 0))                             # extra growing halls, used only for the taller test case
NAME = "Espalier"
SITE = dict(place="East Meadow, Long Island, New York", lat=40.72, lon=-73.56, x0=-38.0, x1=98.0, y0=-74.0, y1=46.0)       # an invented four-acre parcel near the thesis site
SITE_M2 = 136.0*120.0
W, D = 60.0, 30.0                       # tower plate, long side faces south. x runs east, y runs north, z up
CW, CY0, CY1 = 9.0, 6.0, 24.0           # end cores: 9 m wide at the east and west ends, y from 6 to 24
HX0, HX1, HY0, HY1 = 9.0, 51.0, 0.9, 29.1   # the clear hall between the cores
COLX, COLY = (9.0, 19.5, 30.0, 40.5, 51.0), (0.6, 9.0, 21.0, 29.4)
PX0, PX1, PY0, PY1 = -18.0, 78.0, -36.0, 30.0   # podium, two storeys, south of and beside the tower
GX0, GX1, GY0, GY1 = -12.0, 72.0, -33.0, -4.0   # greenhouse on the podium roof
SLAB, F2F, HB = .35, 5.0, 10.0          # slab, normal floor, tall growing hall
TIERS, TIER_H = 17, .50
TOWER = [("L1", "Supermarket and marketplace", "market", 6.0), ("L2", "Food hall, packing and community", "pack", 5.0), ("L3", "Nursery and seed lab", "nursery", F2F), ("L4", "Mechanical A", "mech", F2F)] \
      + [(f"L{i}", f"Growing hall {j+1}, leafy greens", "greens", HB) for j, i in enumerate((5, 7, 9, 11))] + [("L13", "Mechanical B", "mech", F2F)] \
      + [(f"L{i}", f"Growing hall {j+5}, leafy greens", "greens", HB) for j, i in enumerate((14, 16, 18, 20))] + [("L22", "Growing hall 9, herbs", "herbs", HB), ("L24", "Strawberries", "berries", F2F), ("L25", "Mushrooms", "mushrooms", F2F), ("L26", "Crop lab, leased", "lab", F2F)] \
      + [("L27", "Sky garden, restaurant and lookout", "sky", HB), ("L29", "Rooftop plant and crown", "roofplant", HB)]
if EXTRA: TOWER[-3:-3] = [(f"X{i}", "Extra growing hall", "greens", HB) for i in range(EXTRA)] + [("XM", "Mechanical C", "mech", F2F)]
BASE = [("B1", "Cold store, water plant and fish", "b1", 5.0), ("B2", "Tanks", "b2", 5.0)]
def levels(prog=TOWER):
    """[(key, name, use, z of floor, height)] with basements first."""
    out, z = [], 0.0
    for k, n, u, h in BASE: z -= h; out.append((k, n, u, z, h))
    out = out[::-1]; z = 0.0
    for k, n, u, h in prog: out.append((k, n, u, z, h)); z += h
    return out
def height(prog=TOWER): return sum(l[3] for l in prog)
def count(use, prog=TOWER): return sum(1 for l in prog if l[2] == use)
RX0, RX1 = 11.6, 48.4                                                      # racks stop 2.6 m short of the cores for cranes, tray lifts and cooling units
# rack rows as (y0, y1). The gaps are crane aisles (1.6 m) and two flues that hide the columns at y = 9 and 21
ROWS = [(1.0, 4.0), (5.6, 8.4), (9.6, 12.4), (14.0, 17.0), (18.6, 20.4), (21.6, 24.4), (26.0, 29.0)]
AISLES = [(4.0, 5.6), (12.4, 14.0), (17.0, 18.6), (24.4, 26.0)]
RACK_M2 = sum((b-a)*(RX1-RX0) for a, b in ROWS)*.95                        # 5% lost to posts and trays edges
R = lambda n, *c: (n, *c)
ROOMS = {  # name, x0, y0, x1, y1
    "greens": [R("Growing hall", 9, .9, 51, 29.1)], "herbs": [R("Growing hall", 9, .9, 51, 29.1)], "berries": [R("Growing hall", 9, .9, 51, 29.1)], "mushrooms": [R("Fruiting hall", 9, .9, 34, 29.1), R("Incubation hall", 34, .9, 51, 29.1)],
    "nursery": [R("Germination and seedlings", 9, .9, 40.5, 29.1), R("Seed store and lab", 40.5, .9, 51, 15), R("Tray wash", 40.5, 15, 51, 29.1)],
    "mech": [R("Chillers and pumps", 9, .9, 30, 15), R("Air handling", 9, 15, 30, 29.1), R("Nutrient mixing and recovery", 30, .9, 51, 15), R("Lighting power and switchgear", 30, 15, 51, 29.1)],
    "lab": [R("Lab suite 1", 9, .9, 30, 13.8), R("Lab suite 2", 30, .9, 51, 13.8), R("Lab suite 3", 9, 16.2, 30, 29.1), R("Lab suite 4", 30, 16.2, 51, 29.1), R("Corridor", 9, 13.8, 51, 16.2)],
    "sky": [R("Restaurant and garden", 9, .9, 36, 18), R("Kitchen", 9, 18, 30, 29.1), R("Lookout", 36, .9, 51, 29.1), R("Event room", 30, 18, 36, 29.1)],
    "roofplant": [R("Hybrid roof coolers", 9, .9, 30, 29.1), R("Fans, flues and stacks", 30, .9, 40.5, 29.1), R("Lift machines and house tank", 40.5, .9, 51, 29.1)],
    "b1": [R("Cold store", 9, .9, 30, 15), R("Fish hall", 9, 15, 30, 29.1), R("Water treatment", 30, .9, 51, 15), R("Fire pump and house pumps", 30, 15, 51, 29.1)], "b2": [R("Rain tank", 9, .9, 30, 15), R("Irrigation tank", 30, .9, 51, 15), R("Fire tank", 9, 15, 30, 29.1), R("Condensate tank", 30, 15, 51, 29.1)],
    "market": [R("Supermarket", -18, -36, 42, 0), R("Marketplace hall", 42, -36, 78, 0), R("Stock and receiving", 9, 9, 51, 29.1), R("Fresh prep", 9, 0, 42, 9), R("Tower lobby", 42, 0, 51, 9), R("Loading dock", -18, 0, 0, 18), R("Food bank depot", -18, 18, 0, 30), R("Energy center", 60, 0, 78, 30)],
    "pack": [R("Food hall", 42, -36, 78, -12), R("Teaching kitchen and classrooms", 42, -12, 78, 0), R("Offices and staff", -18, -36, 12, 0), R("Community hall and clinic", 12, -36, 42, 0), R("Packing hall", 9, .9, 51, 29.1), R("Finished goods cold store", -18, 0, 0, 30), R("Energy center, upper part", 60, 0, 78, 30)]}
CORE_W = [("Stair A", 0, 6, 3, 13), ("Lockers and air shower", 3, 6, 9, 10.6), ("Passenger lifts", 3, 13.4, 9, 18), ("Lift lobby", 3, 10.6, 9, 13.4), ("Data and PoE room", 0, 13, 3, 18), ("Toilets", 0, 18, 5, 24), ("Drain and vent shaft", 5, 18, 9, 24)]
CORE_E = [("Stair B", 57, 17, 60, 24), ("Freight lifts", 51, 13.4, 57, 19), ("Goods lobby", 51, 10.6, 57, 13.4), ("Pipe and nutrient shaft", 51, 6, 55, 10.6), ("Air and flue shaft", 55, 6, 60, 10.6), ("Vestibule", 57, 10.6, 60, 17), ("Electrical riser", 51, 19, 57, 24)]
GFA_TOWER = W*D; GFA_POD = (PX1-PX0)*(PY1-PY0); POD_OUT = GFA_POD - GFA_TOWER
GH_M2 = (GX1-GX0)*(GY1-GY0)
def modules(prog=TOWER): return sum(round(l[3]/5) for l in prog)
def areas(prog=TOWER):
    """Floor area m2. Slab area is what is built; a tall hall has one slab for two storeys of height."""
    t = sum(1 for l in prog if l[2] not in ("market", "pack")); return dict(tower=t*GFA_TOWER, podium=2*GFA_POD, basement=2*GFA_TOWER, greenhouse=GH_M2)
def room_m2(use, name): r = next(r for r in ROOMS[use] if r[0] == name); return (r[3]-r[1])*(r[4]-r[2])
