"""Crops, energy, water and the town. Every assumption sits in a table with its reason."""
import math
from .program import *
from . import sun
LB = 2.20462
# yield kg per m2 of growing surface a year; ppfd at the leaf; hours; tiers; kwh_other = fans, pumps, handling per kg; share sold; labor h per kg
# Greens and herbs are the planting plan in crops.py added up crop by crop; a test keeps the two in step. Herbs grow taller, so their hall holds fewer shelves; its figures are spread over the full 17 tiers.
CROPS = {
 "greens":    dict(name="Leafy greens", y=63.7, ppfd=238, h=16, tiers=17, sold=.90, lab=.0470, why="Eight kinds of greens added up crop by crop. The published range is 60 to 105 kg"),
 "herbs":     dict(name="Herbs", y=27.0, ppfd=225, h=16, tiers=17, sold=.85, lab=.106, why="Cilantro, parsley, basil, dill and mint added up. Under half the weight of lettuce"),
 "berries":   dict(name="Strawberries", y=35., ppfd=300, h=15, tiers=5, sold=.85, lab=.250, why="Estimate. Few farms publish"),
 "mushrooms": dict(name="Mushrooms", y=100., ppfd=5, h=12, tiers=4, sold=.90, lab=.070, why="Oyster and lion's mane on bought-in blocks, ten cycles a year. Estimate"),
 "tomato":    dict(name="Tomatoes", y=50., ppfd=0, h=16, tiers=1, sold=.92, lab=.025, why="Heated, lit greenhouses reach 60 or more"),
 "pepcuc":    dict(name="Peppers and cucumbers", y=40., ppfd=0, h=16, tiers=1, sold=.92, lab=.025, why="Half peppers near 28 kg, half cucumbers near 52 kg"),
}
PPE = 3.0; HIT = .90                                                        # lamp output in micromoles a joule including drivers; share of light that lands on leaves
GH_CROP = GH_M2*.86/2; GH_DLI = 22.0; GH_TRANS = .60                          # crop floor for each of the two vine crops on the podium roof; daily light they need; light through roof glass and frame
def surface(crop): return GH_CROP if crop in ("tomato", "pepcuc") else RACK_M2*CROPS[crop]["tiers"]
def lamp_w(crop): c = CROPS[crop]; return c["ppfd"]/HIT/PPE                 # W per m2 of growing surface
def roof_light():
    """Sun and lamp light in the roof greenhouse, by month: (sun mol/m2 a day, lamp mol/m2 a day)."""
    return [(s := sun.month(m, 0, 0)*sun.MOL*GH_TRANS, max(0, GH_DLI - s)) for m in range(12)]
def lamp_kwh(crop):                                                         # a year, per m2 of growing surface
    if crop in ("tomato", "pepcuc"): return sum(l*d for (s, l), d in zip(roof_light(), sun.DAYS))*1e6/HIT/PPE/3.6e6
    c = CROPS[crop]; return lamp_w(crop)*c["h"]*365/1000
def floors(prog=TOWER):
    n = {k: count(k, prog) for k in ("greens", "herbs", "berries", "mushrooms")}; n["tomato"] = n["pepcuc"] = 1; return n
def harvest(prog=TOWER): return {k: n*surface(k)*CROPS[k]["y"] for k, n in floors(prog).items()}    # kg a year
# ---- energy
FAN = .085; COP_E = 5.0; COP_A = .72                                        # fans and pumps as a share of lamp power; electric and absorption chillers
ENG = dict(eff=.404, btu=3412/.404, heat=9.65e6/2970/3412, cost17=2350, om17=.014, co2=988)   # 3 MW lean-burn engine, US DOE fact sheet: heat is kWh of hot water per kWh of power
# Hybrid roof coolers: a dry coil first, wet only when the air is too warm. Typical monthly mean air temperature near the site, C.
AIR = [.6, 1.7, 5.1, 10.4, 15.8, 21.2, 24.6, 24.0, 20.3, 14.2, 8.6, 3.7]; T_DRY, T_WET, SPREAD = 5.0, 22.0, 5.0; DRY_FAN = .012   # all dry below 5 C, all wet above 22 C, hours spread 5 C around the mean; extra fan kWh per kWh shed dry
def dry_month(m):
    """Share of that month's heat the coolers shed without water."""
    n = 0; w = 0
    for i in range(-30, 31): z = i/10; g = math.exp(-z*z/2); T = AIR[m]+SPREAD*z; n += g; w += g*min(1, max(0, (T_WET-T)/(T_WET-T_DRY)))
    return w/n
DRY = [dry_month(m) for m in range(12)]
from .sun import DAYS as _D
DRY_YEAR = sum(a*b for a, b in zip(DRY, _D))/365
def energy(prog=TOWER):
    n = floors(prog); lamp = {k: v*surface(k)*lamp_kwh(k)/1e6 for k, v in n.items()}; L = sum(lamp.values())                       # GWh
    nurs = .06*L; farm = L + nurs; fans = FAN*farm; g = areas(prog); bld = (g["podium"]*170 + count("lab", prog)*GFA_TOWER*220 + count("sky", prog)*GFA_TOWER*260 + g["tower"]*30 + g["basement"]*60)/1e6; cold = .035*harvest(prog)["greens"]*2.2/1e6 + .25
    cool_th = farm*1.04 + fans + .35*bld                                     # GWh of heat to remove
    use0 = farm + fans + bld + cold; peak = farm*1e6/(16*365)*.80/1000 + (fans+bld+cold)*1e6/8760/1000*1.4        # MW, with a fifth of the rooms dark at any hour
    p = pv(prog); gen_share = .90; x = use0*1.05
    for _ in range(30): chp = gen_share*(x - p["gwh"]); ab = min(chp*ENG["heat"]*COP_A*.85, cool_th*.95); el = (cool_th-ab)/COP_E; shed = cool_th+el+ab/COP_A; hyb = shed*DRY_YEAR*DRY_FAN; x = use0 + el + ab*.03 + hyb
    kg = harvest(prog)
    fuel = chp*1e6*ENG["btu"]/1e6                                            # MMBtu a year
    return dict(lamp=lamp, lamps=L, nursery=nurs, fans=fans, building=bld, cold=cold, cooling=cool_th, absorption=ab, chillers=el+ab*.03+hyb, coolers=hyb, total=x, pv=p["gwh"], chp=chp, grid=x-chp-p["gwh"], peak=peak+el*1e6/8760/1000*1.3, fuel=fuel, heat=chp*ENG["heat"], co2_chp=chp*1e6*ENG["co2"]/2204.62/1000,
        peak_shed=shed*1e6/8760*1.35, per_kg_greens=(lamp_kwh("greens")*(1+.06)*(1+FAN+1.04/COP_E*(1-ab/cool_th)+hyb/farm))/CROPS["greens"]["y"], per_kg_greens_grid=(lamp_kwh("greens")*1.06*(1+FAN+1.04/COP_E+hyb/farm))/CROPS["greens"]["y"])
def pv(prog=TOWER):
    aw = 25*42*1.45; roof = 340.; pod = 420.; car = 2600.; kwp = lambda a: a*.215; pr = .84                 # awnings on the south face, tower roof clear of the coolers, podium edge, parking canopies
    g = (kwp(aw)*sun.year(35, 0)*.90 + kwp(roof+pod)*sun.year(10, 0) + kwp(car)*sun.year(7, 0))*pr/1e6; return dict(awning=aw, roof=roof, podium=pod, car=car, kwp=kwp(aw+roof+pod+car), gwh=g)
# ---- water
GAL = 3.785
WELL_GPM = 45.0; WELL_USE = .80                                            # the state permit starts above 45 gallons a minute; pumped four hours in five
def water(prog=TOWER, own=True, hybrid=True, well=True):
    """Whole-building water balance, million litres a year, worked month by month. own=False is the all-grid case with electric chillers only."""
    kg = harvest(prog); veg = sum(kg.values()); need = kg["greens"]*3.0+kg["herbs"]*5+kg["berries"]*12+kg["mushrooms"]*2+(kg["tomato"]+kg["pepcuc"])*15; tr = (kg["greens"]*22+kg["herbs"]*40+kg["berries"]*60+(kg["tomato"]+kg["pepcuc"])*22)
    rain = (GFA_POD + 2600)*1.10*.85*1000; rain_used = rain*.70             # litres: 1.10 m of rain a year, 85% caught, 70% of that used before the tank overflows
    dom = (areas(prog)["podium"]*1.6 + 230*45)*365
    e = energy(prog); ab = e["absorption"] if own else 0; el = (e["cooling"]-ab)/COP_E
    reject = e["cooling"] + el + ab/COP_A                                    # GWh a year sent to the roof: room heat, chiller power, and the engine heat that drives the absorption machines
    bleed = .05*(tr+need); farm = need + bleed                               # a twentieth of the nutrient water is dumped so salts do not build up, an estimate
    ro = farm/.75; brine = ro - farm                                         # reverse osmosis passes three quarters; the rest feeds the coolers when they run wet
    evap = blow = tower = pumped = fresh = spill = 0.; months = []
    for m, d in enumerate(sun.DAYS):
        ev = reject*1e6*d/365*(1-(DRY[m] if hybrid else 0))*3.6/2.43*.85; bl = ev/(5-1); t = ev+bl; b_ = min(t, brine*d/365); w = min(t-b_, WELL_GPM*WELL_USE*1440*d*GAL) if well else 0.     # 2.43 MJ evaporates a litre; five cycles of concentration
        evap += ev; blow += bl; tower += t; pumped += w; fresh += t-b_-w; spill += brine*d/365-b_; months.append((t/1e6, w/1e6, b_/1e6, (t-b_-w)/1e6))
    city = ro - rain_used + fresh + dom; sewer = dom*.95 + blow + bleed + spill
    R = dict(makeup=need, transpired=tr, condensate=tr*.90, rain=rain, rain_used=rain_used, domestic=dom, bleed=bleed, farm=farm, brine=brine, spill=spill, evap=evap, blowdown=blow, tower=tower, well=pumped, fresh=fresh, city=city, sewer=sewer, field=kg["greens"]*250+(veg-kg["greens"])*180); R = {k: v/1e6 for k, v in R.items()}
    R["months"] = months; R["reject"] = reject; R["gpd"] = city/365/GAL; R["sewer_gpd"] = sewer/365/GAL; R["tower_gpm"] = tower/365/1440/GAL; R["mgal"] = city/GAL/1e6; R["sewer_mgal"] = sewer/GAL/1e6; return R
# ---- the town
TOWN_POP = 11000
BASKET = {  # lb a person a year: (amount, crop, note)
 "Lettuce and other greens": (28.6, "greens", "USDA 2024"), "Tomatoes": (19.0, "tomato", "USDA 2024"), "Peppers and cucumbers": (18.9, "pepcuc", "USDA 2023 peppers, 10.9; cucumbers about 8, estimate"), "Strawberries": (8.0, "berries", "Estimate"), "Mushrooms": (2.6, "mushrooms", "Estimate"), "Fresh herbs": (.8, "herbs", "Estimate")}
FRESH_VEG = 148.0
def town(pop=TOWN_POP):
    """Growing surface and hall floors needed to give a town all it eats of the crops that suit the building."""
    R = {}
    for k, (lb, c, n) in BASKET.items():
        kg = lb/LB*pop/CROPS[c]["sold"]; m2 = kg/CROPS[c]["y"]; R[k] = dict(lb=lb, crop=c, kg=kg, m2=m2, floors=m2/surface(c), kwh=m2*lamp_kwh(c)*(1.3 if c != "mushrooms" else 1) + (kg*2.5 if c == "mushrooms" else 0), note=n)
    return R
def calories(pop=TOWN_POP, kcal=2100):
    """What it would take to grow every calorie of a full diet indoors, from plant physics: 1 g of dry matter per mol of light, 60% of it edible, 4 kcal a gram."""
    g = kcal/4; mol = g/.60/1.0; kwh = mol*1e6/HIT/PPE/3.6e6*1.3; m2 = mol/30.; return dict(mol=mol, kwh_day=kwh, mw=kwh*pop/24/1000, gwh=kwh*pop*365/1e6, m2=m2*pop, floors=m2*pop/(RACK_M2*7), cost=kwh*.185)
def feeds(prog=TOWER):
    kg = harvest(prog); return {k: kg[c]*CROPS[c]["sold"]*LB/lb for k, (lb, c, n) in BASKET.items() if kg.get(c)}
# ---- glass and wall choices for one square metre of south wall over a year
GLASS = [  # name, plant light through, solar heat gain, U W/m2K, $ per m2 installed, note
 ("Single low-iron, anti-reflective", .83, .88, 5.6, 620, "Most light, but it sweats and leaks heat"), ("Double low-iron, diffuse, anti-reflective", .78, .76, 2.7, 880, "Chosen for the roof greenhouse, inner pane laminated"), ("Double low-iron, diffuse, soft low-e", .69, .58, 1.3, 960, "Equal value. Better where gas is dear or winters colder"),
 ("Triple low-iron, two low-e", .58, .47, .75, 1280, "Too much light lost for vines"), ("Office low-e, neutral", .55, .37, 1.4, 900, "Chosen for the market, lab and sky garden"), ("ETFE cushion, three layer", .72, .70, 1.9, 780, "Close behind. Cheap to replace, but easy to cut and noisy in rain"), ("See-through solar glass, 40% open", .32, .30, 1.4, 1350, "Steals light from the crop"),
 ("Insulated opaque panel", 0, .02, .18, 640, "Chosen for growing halls on the north, east and west"), ("Insulated panel with solar awning", 0, .02, .18, 990, "Chosen for growing halls on the south")]
def glass_value(t, g, U, awning=False, plane="wall"):
    """Yearly value of a m2 of skin, $: lamp power saved, less heat lost and heat to remove. plane = roof (greenhouse) or wall (south wall of a stacked hall, where sun reaches only the ends of the racks)."""
    tilt = 22 if plane == "roof" else 90; sunk = sun.year(tilt, 0); lit = plane == "roof"
    useful = sum(min(sun.month(m, tilt, 0)*MOLK*t*.80, GH_DLI)*DY for m, DY in enumerate(sun.DAYS)) if lit else sunk*MOLK*t*.06
    kwh_l = useful*1e6/HIT/PPE/3.6e6; heat = (U*24*2650/1000 if lit else 0)/.85*3412/1e6*11.06; cool = sunk*g*(.30 if lit else .75)/COP_E
    return kwh_l*1.1*PRICE - heat - cool*PRICE + (1.45/F2F*.215*sun.year(35, 0)*.9*.84*PRICE if awning else 0)
MOLK = sun.MOL; PRICE = .13
