"""The one-town building: a low farm that grows the salad crops for 11,000 people. Size, energy, water, people. Change the numbers here first."""
import math
from . import farm as f, sun, crops as cr
SF = 10.7639; POP = 11000; HOMES = POP/2.5
SITE = dict(x0=-40., x1=98., y0=-14., y1=104.)
GX0, GX1, GY0, GY1 = 0., 84., 0., 64.; BAYS = 10                              # greenhouse south, ten bays
BX0, BX1, BY0, BY1 = 0., 84., 65., 86.; EAVE, RIDGE = 7.5, 8.55; FRAME = 6.0  # the barn, steel frames every 6 m
ROOMS = [("Market and farm shop", 0, 65, 18, 86), ("Teaching kitchen", 18, 65, 27, 75.5), ("Food bank pantry", 18, 75.5, 27, 80.5), ("Staff and toilets", 18, 80.5, 27, 86), ("Packing", 27, 65, 39, 79), ("Cold store", 27, 79, 39, 86), ("Growing hall", 39, 65, 69, 86), ("Nursery", 69, 65, 76.5, 75.5), ("Mushroom rooms", 76.5, 65, 84, 75.5), ("Plant room", 69, 75.5, 84, 86)]
WALLX = (18., 27., 39., 69.)
RX0, RX1 = 40.8, 67.4; ROW_W = 1.6; AISLE = 1.55; ROWS = [(BY0+.25+AISLE+i*(ROW_W+AISLE), BY0+.25+AISLE+i*(ROW_W+AISLE)+ROW_W) for i in range(6)]; TIERS, TIER_H, Z0 = 11, .50, .35
RACK_M2 = len(ROWS)*ROW_W*(RX1-RX0)*.95*TIERS                                  # shelf area
MUSH_M2 = 4*2*1.5*9.0*.95*1.42                                                 # two racks of four shelves, 1.5 x 9 m, blocks stacked on both faces
GH_CROP = (GX1-GX0)*(GY1-GY0)*.86; BARN_M2 = (BX1-BX0)*(BY1-BY0); GH_M2 = (GX1-GX0)*(GY1-GY0)
NEED = {k: v for k, v in f.town(POP).items() if v["crop"] != "berries"}       # strawberries lose money under lamps, so local fields keep them
def surfaces(): return dict(greens=NEED["Lettuce and other greens"]["m2"], herbs=NEED["Fresh herbs"]["m2"], tomato=NEED["Tomatoes"]["m2"], pepcuc=NEED["Peppers and cucumbers"]["m2"], mushrooms=NEED["Mushrooms"]["m2"])
def harvest(): return {k: m*f.CROPS[k]["y"] for k, m in surfaces().items()}    # kg a year
HOURS = dict(greens=.075, herbs=.15, tomato=.030, pepcuc=.030, mushrooms=.080)  # hours a kg by hand with lifts, not cranes: about 60% more than the tower for greens
STAFF = [("Farm manager and head grower", 1, 105e3), ("Assistant grower", 1, 78e3), ("Sales and food safety", 1, 82e3), ("Maintenance technician", 1, 80e3), ("Teacher and volunteers' lead", .5, 70e3), ("Shop staff", 2, 48e3)]
FTE = 1900.
def crew(): h = {k: kg*HOURS[k] for k, kg in harvest().items()}; H = sum(h.values()); return dict(hours=h, total=H, farm=H/FTE, staff=sum(n for _, n, _ in STAFF), jobs=H/FTE+sum(n for _, n, _ in STAFF))
# ---- power and heat, month by month
UA = 2.7*GH_M2*1.30+.33*.6*GH_M2*4.9                                          # W per C: double glass over 1.3 times the floor, plus 0.6 air changes an hour
TIN = 18.0; COP = 3.9; PV_KWP = BARN_M2/2*.90*.215+520*.215                    # chillers that throw their heat into water at 45 C; panels on the barn's south slope and over 520 m2 of parking
def energy():
    S = surfaces(); lamp = {k: S[k]*f.lamp_kwh(k)/1e6 for k in ("greens", "herbs")}; hall = sum(lamp.values()); nurs = .06*hall; mush = harvest()["mushrooms"]*2.5/1e6; gh = [(S["tomato"]+S["pepcuc"])*l*d*1e6/f.HIT/f.PPE/3.6e6/1e6 for (s, l), d in zip(f.roof_light(), sun.DAYS)]; fans = f.FAN*(hall+nurs)+.03*GH_M2*24*365*.35/1e6*.4; bld = 700*190/1e6+(BARN_M2-700)*25/1e6; cold = 84*350/1e6
    cool = (hall+nurs)*1.04+mush*.6; M = []
    for m, d in enumerate(sun.DAYS):
        heat = cool/12*(1+1/COP); need = UA*max(0, TIN-f.AIR[m])*24*d/1e9                             # GWh. Night and dull hours
        free = min(1., .16+.02*max(0, f.AIR[m]))*need + gh[m]*.75; net = max(0, need-free); M.append((need, net, min(net, heat*.90), max(0, net-heat*.90)))
    el = cool/COP; use = hall+nurs+mush+sum(gh)+fans+bld+cold+el; pv = PV_KWP*sun.year(8, 0)*.84/1e6
    lampkw = {k: S[k]*f.lamp_w(k)/1000 for k in lamp}; peak = sum(lampkw.values())*1.06*.75+sum(gh)*1e6/1450*.9+(fans+bld+cold)*1e6/8760*1.6+el*1e6/8760*1.4
    return dict(hall=hall, nursery=nurs, mushrooms=mush, greenhouse=sum(gh), fans=fans, building=bld, cold=cold, chillers=el, total=use, pv=pv, grid=use-pv, peak=peak, heat_need=sum(x[1] for x in M), heat_free=sum(x[2] for x in M), heat_gas=sum(x[3] for x in M), months=M, cooling=cool, cooling_kw=cool*1e6/8760*1.5, kwp=PV_KWP)
RAIN = [81, 72, 105, 107, 93, 101, 102, 101, 94, 99, 89, 98]; TANK = 450.      # mm a month, a typical year near New York; cubic metres
def water():
    kg = harvest(); need = (kg["greens"]*3+kg["herbs"]*5+(kg["tomato"]+kg["pepcuc"])*15+kg["mushrooms"]*2)/1000   # cubic metres of new water a year after reuse; vines are not recycled from the air
    share = [.55, .65, .9, 1.1, 1.3, 1.45, 1.5, 1.4, 1.1, .85, .65, .55]; share = [s/sum(share) for s in share]; t = TANK/2; city = 0; M = []
    for _ in range(2):
        city = 0; M = []
        for m in range(12): inn = RAIN[m]/1000*(GH_M2+BARN_M2)*.85; n = need*share[m]; t += inn; u = min(n, t); t = min(TANK, t-u); city += n-u; M.append((inn, n, u, n-u))
    dom = 1100.; return dict(crops=need, rain=sum(x[2] for x in M), fallen=sum(x[0] for x in M), city_crops=city, people=dom, city=city+dom, gpd=(city+dom)/365*264.172, sewer=dom*.95+need*.06, months=M)
# ---- first-pass frame check
def frame(snow=1.0, dead=.55, wind=1.1):
    w = (1.2*dead+1.6*snow)*FRAME; L = BY1-BY0; M = w*L*L/14; Z = M*1e6/(.9*345)/1e3; return dict(w=w, moment=M, zx=Z, section="W24x55", have=2212., ratio=Z/2212., slab=(TIERS*(30+15)*9.81/1000))    # knee moment near wL2/14 for a pinned portal; Zx in cm3
if __name__ == "__main__":
    import json; print(json.dumps(dict(rack=RACK_M2, mush=MUSH_M2, gh=GH_CROP, s=surfaces(), h=harvest(), crew=crew()["jobs"], e={k: v for k, v in energy().items() if k != "months"}, w={k: v for k, v in water().items() if k != "months"}, fr=frame()), indent=0))
