"""Where the food goes and who does the work. Produce comes from the crop table; jobs come from hours of work, not from a slogan."""
from . import farm as f
from .program import *
FTE = 1900.0                                                                # paid hours a year in one full-time job
SERVE = dict(greens=(85, "3 oz of leaves"), herbs=(15, "half an ounce"), berries=(147, "a cup"), mushrooms=(84, "3 oz"), tomato=(148, "one medium"), pepcuc=(148, "one medium pepper"))     # grams in a serving, FDA label sizes for raw produce where they exist
KCAL = dict(greens=160, herbs=250, berries=320, mushrooms=330, tomato=180, pepcuc=200)      # kcal a kg, round figures from USDA food tables
EAT = dict(greens=28.6, herbs=.8, berries=8.0, mushrooms=2.6, tomato=19.0, pepcuc=18.9)     # lb a person a year, as in farm.BASKET
PLAN = [  # what the eight greens halls plant
 ("Baby lettuce mixes", 2.75), ("Romaine and butterhead", 2.5), ("Spinach", 1), ("Baby kale and chard", .7), ("Arugula and mustards", .65), ("Bok choy and other Asian greens", .4)]
CHANNEL = dict(grocery=.65, food_service=.17, own_store=.08, food_bank=.10)
NASSAU = 1398939                                                            # Census estimate, July 2025
KEYS = [("baby_lettuce",), ("head_lettuce",), ("spinach",), ("baby_kale", "chard"), ("arugula", "mustards"), ("bok_choy",)]     # the same rows in the crop library
def _shares():
    from . import crops as cr
    s = [sum(cr.PLAN[k]*cr.model(cr.C[k])["sold"] for k in ks) for ks in KEYS]; return [x/sum(s) for x in s]
def produce():
    kg = f.harvest(); R = {}
    for k, v in kg.items():
        c = f.CROPS[k]; sold = v*c["sold"]; R[k] = dict(name=c["name"], m2=f.floors()[k]*f.surface(k), grown=v*f.LB, sold=sold*f.LB, waste=(v-sold)*f.LB, day=sold*f.LB/365, servings=sold*1000/SERVE[k][0], size=SERVE[k][1], people=sold*f.LB/EAT[k])
    g = R["greens"]["sold"]; T = dict(grown=sum(r["grown"] for r in R.values()), sold=sum(r["sold"] for r in R.values()), servings=sum(r["servings"] for r in R.values())); T["waste"] = T["grown"]-T["sold"]; T["day"] = T["sold"]/365
    T["acres"] = sum(r["m2"] for r in R.values())/4047; T["packs"] = g*CHANNEL["grocery"]/(5/16); T["packs_day"] = T["packs"]/365; T["trucks"] = T["day"]/14000; T["nassau"] = R["greens"]["people"]/NASSAU
    T["kcal_people"] = sum(kg[k]*f.CROPS[k]["sold"]*KCAL[k] for k in kg)/(2100*365); T["meals"] = g*CHANNEL["food_bank"]/1.2
    return dict(crops=R, total=T, channels={k: g*v for k, v in CHANNEL.items()}, plan=[(n, h, s*g) for (n, h), s in zip(PLAN, _shares())])
# ---- jobs. (role, how many full-time, yearly cost each with taxes and benefits, who pays, why)
TASKS = [("Seeding, nursery and transplanting", .14), ("Tray crane and robot operators", .14), ("Crop care and scouting", .12), ("Harvest and packing", .46), ("Cleaning and food-safe washing", .14)]    # split of the farm hours, an estimate
def jobs(wage=31.0):
    kg = f.harvest(); hrs = {k: kg[k]*f.CROPS[k]["lab"] for k in kg}; H = sum(hrs.values()); sf = lambda u, n: room_m2(u, n)*SF
    farm = [(n, H*s/FTE, wage*FTE, "Farm", "Hours per kg of each crop, from the workbook") for n, s in TASKS]
    office = [("Head growers and plant scientists", 8, 145e3), ("Food safety and quality lab", 8, 110e3), ("Sales, customer service, logistics", 11, 125e3), ("Automation, data and network", 8, 150e3), ("Finance, people, training, management", 10, 160e3)]
    plant = [("Engine, chiller and water plant operators", 10, 135e3), ("Mechanics, electricians, lift and rack technicians", 14, 125e3), ("Security, cleaning and grounds", 14, 72e3)]
    learn = [("Teaching kitchen, tours and events", 8, 78e3)]
    out = [r for r in farm]+[(n, c, w, "Farm office", "Staffing plan, estimate") for n, c, w in office]+[(n, c, w, "Building", "Two on shift day and night for the plant, estimate") if "operators" in n else (n, c, w, "Building", "Staffing plan, estimate") for n, c, w in plant]+[(n, c, w, "Building", "About 60,000 visitors a year, estimate") for n, c, w in learn]
    store = sf("market", "Supermarket")*19.59*52/237.76/FTE                  # FMI: weekly sales a sq ft, and sales per labor hour
    ten = [("Supermarket", store, 58e3, "FMI averages: $19.59 a sq ft a week, $237.76 of sales per hour worked"), ("Marketplace, 18 stalls", 18*2.0, 55e3, "Two people a stall, estimate"), ("Food hall kitchens", sf("pack", "Food hall")/230, 55e3, "One job per 230 sq ft, estimate"), ("Restaurant", 28, 60e3, "Estimate"), ("Crop lab tenants", GFA_TOWER*.70*SF/450, 140e3, "One job per 450 sq ft, estimate"), ("Food bank depot", 6, 65e3, "Estimate")]
    out += [(n, c, w, "Tenants", y) for n, c, w, y in ten]+[("Delivery drivers", 9, 95e3, "Contractors", "Four trucks a day, seven days, estimate")]
    by = {}
    for n, c, w, who, y in out: by[who] = by.get(who, 0)+c
    own = sum(by[k] for k in ("Farm", "Farm office", "Building"))
    return dict(rows=[(n, c, w, who, y) for n, c, w, who, y in out], by=by, own=own, total=sum(by.values()), hours=H, office_pay=sum(c*w for n, c, w in office+learn), plant_pay=sum(c*w for n, c, w in plant), pay=sum(c*w for n, c, w, who, y in out))
DANVILLE = dict(lb=3.0e6, jobs=158)                                          # AeroFarms' Virginia farm: stated capacity and planned jobs, 2022
def check_labor():
    """Pounds sold per job on the farm's own payroll, against the one large farm that published both numbers."""
    J = jobs(); lb = produce()["total"]["sold"]; ours = lb/J["own"]; theirs = DANVILLE["lb"]/DANVILLE["jobs"]; need = lb/theirs; other = J["own"]-J["by"]["Farm"]; return dict(ours=ours, theirs=theirs, ratio=ours/theirs, need=need, laborx=(need-other)/J["by"]["Farm"])
def build_jobs(building, equipment, site, soft):
    """Work to build it. Labor share of cost over a loaded union rate, which gives hours."""
    craft = (building*.42 + equipment*.15 + site*.40)/115.0; pro = soft*.60/180.0; return dict(craft_hours=craft, craft=craft/1800, pro=pro/1800, years=4.0, avg=craft/1800/4.0, peak=craft/1800/4.0*1.8, per_sf=craft/(sum(v for k, v in areas().items() if k != "greenhouse")*SF))
