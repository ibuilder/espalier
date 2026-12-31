"""The crop library: what could grow here, the life of each crop day by day, and what one hall of it earns.
Every number marked S has a published anchor (see SRC). The rest are estimates to be replaced by test-hall records."""
from . import farm as f
from .program import *
KEYS = "key name group place germ nursery first window kg dli temp ec ph height dm hi price labor inputs pack sold eat form density nurs_density start stop watch src".split()
# germ, nursery: days before the hall. first: days in the hall to the first harvest. window: days of picking after that. kg: per m2 of tray over the whole cycle.
# dli: mol of light a m2 a day. height: cm at harvest. dm: dry share. hi: share of the dry plant that is sold. price: net $ a lb. labor: hours a kg. inputs: $ a lb grown. pack: $ a lb sold. eat: lb a person a year.
LIB = [
("baby_lettuce","Baby lettuce","Greens","hall",2,0,19,0,3.4,13.0,"20-22",1.5,5.8,12,.050,.90,7.05,.045,.42,.95,.90,8.0,"rosette",900,0,"Seed, sown thick on a mat","Cut young, long before the plant would send up a flower stalk","Tip burn when air is still","lettuce"),
("head_lettuce","Butterhead and romaine","Greens","hall",2,11,24,0,5.6,14.0,"20-23",1.5,5.8,24,.050,.90,6.00,.050,.42,.95,.90,14.0,"rosette",38,1550,"Seed, one to a plug","Picked as a 5 oz head. Left alone it bolts, flowers and sets seed","Tip burn above 17 mol of light","lettuce"),
("spinach","Baby spinach","Greens","hall",3,0,17,0,2.3,14.0,"18-20",1.6,5.8,14,.085,.85,7.05,.045,.50,.95,.88,2.5,"rosette",1100,0,"Seed, primed so it sprouts evenly","Cut at four to six leaves. Long days make it bolt","Pythium root rot. Keep the water at 20 C and change tanks often","spinach"),
("baby_kale","Baby kale","Greens","hall",2,0,22,0,2.4,14.0,"18-21",1.7,5.9,15,.100,.85,7.05,.045,.45,.95,.90,.8,"rosette",800,0,"Seed","Cut young. A full plant lives two years and flowers after a cold winter","Slow start","babyleaf"),
("chard","Baby chard","Greens","hall",4,0,24,0,2.9,14.0,"19-22",1.8,6.0,16,.080,.85,6.50,.045,.48,.95,.90,.2,"rosette",700,0,"Seed cluster","Cut young. Flowers in its second year","Uneven sprouting","babyleaf"),
("arugula","Arugula","Greens","hall",2,0,17,0,2.1,14.0,"18-21",1.6,5.9,14,.085,.88,8.00,.045,.45,.95,.90,.5,"rosette",1300,0,"Seed","Cut before it bolts, which is fast in heat","Turns bitter when warm","babyleaf"),
("mustards","Mizuna and mustards","Greens","hall",2,0,18,0,2.6,14.0,"18-22",1.7,5.9,16,.075,.88,7.50,.045,.45,.95,.90,.2,"rosette",1100,0,"Seed","Cut before it bolts","Few buyers know it","babyleaf"),
("bok_choy","Baby bok choy","Greens","hall",2,10,20,0,4.6,15.0,"18-22",1.8,6.0,18,.050,.90,4.00,.045,.42,.70,.90,1.0,"rosette",60,1550,"Seed, one to a plug","Picked as a small head. Cold then long days make it flower","Low price","babyleaf"),
("watercress","Watercress","Greens","hall",5,10,20,40,8.0,14.0,"18-22",1.4,6.2,20,.070,.80,9.00,.080,.50,1.60,.88,.05,"bush",150,1550,"Seed or cuttings","Cut again and again for about six weeks, then replanted","Small market","herbs"),
("micro_radish","Radish microgreens","Microgreens","hall",2,0,7,0,2.4,8.0,"20-22",0.8,6.0,8,.060,.90,22.0,.120,2.20,3.00,.90,.02,"micro",9000,0,"Seed, sown shoulder to shoulder","Cut at seed leaves. Most of its food still comes from the seed","Seed is the main cost","micro"),
("micro_broccoli","Broccoli microgreens","Microgreens","hall",2,0,9,0,1.3,8.0,"20-22",0.8,6.0,7,.080,.90,25.0,.150,3.50,3.00,.90,.02,"micro",14000,0,"Seed","Cut at seed leaves","Mold when sown too thick","micro"),
("pea_shoots","Pea shoots","Microgreens","hall",3,0,8,0,1.5,9.0,"18-21",0.8,6.0,12,.090,.85,14.0,.100,2.60,2.20,.90,.03,"micro",3500,0,"Soaked seed","Cut at the first tendrils. Can regrow once","Heavy seed, high cost","micro"),
("sunflower_shoots","Sunflower shoots","Microgreens","hall",3,0,7,0,2.2,9.0,"20-22",0.8,6.0,10,.080,.88,16.0,.130,2.40,2.40,.88,.01,"micro",3000,0,"Soaked seed","Cut at seed leaves, before the first true leaves turn bitter","Hulls stick to leaves","micro"),
("basil","Basil","Herbs","hall",3,14,21,0,2.6,15.0,"23-26",1.6,5.9,34,.090,.80,13.0,.100,.80,3.40,.85,.12,"bush",36,800,"Seed","Cut before flower buds, which end leaf growth","Cold damage below 12 C, even in the truck","herbs"),
("cilantro","Cilantro","Herbs","hall",7,14,21,0,1.7,14.0,"18-21",1.7,6.0,26,.110,.80,11.0,.110,.90,3.20,.85,.25,"bush",60,800,"Split seed","Cut before it bolts. Short days hold it back","Bolts under long days","herbs"),
("parsley","Parsley","Herbs","hall",10,18,28,28,4.5,14.0,"18-22",1.8,6.0,28,.130,.75,10.0,.100,.80,3.20,.85,.15,"bush",36,800,"Seed, very slow","Cut two or three times. Flowers in its second year","Four weeks before it earns anything","herbs"),
("dill","Dill","Herbs","hall",7,14,21,0,1.4,14.0,"18-21",1.6,6.0,36,.120,.80,13.0,.120,.90,3.40,.85,.05,"feather",60,800,"Seed","Cut before flower heads. Long days bring them early","Falls over","herbs"),
("mint","Mint","Herbs","hall",0,21,28,84,7.0,14.0,"18-23",1.8,6.0,38,.140,.70,14.0,.110,.60,3.40,.85,.06,"bush",25,400,"Cuttings from a mother plant","Cut every three weeks for three months, then restarted","Runners invade neighbors","herbs"),
("chives","Chives","Herbs","hall",10,35,28,90,7.5,14.0,"18-22",1.8,6.1,28,.090,.80,15.0,.100,.70,3.40,.88,.03,"grass",60,800,"Seed clump","Cut every three weeks, about five times. The bulb lives for years","Slow start","herbs"),
("strawberry","Strawberries","Fruit","hall",0,28,70,280,34.0,16.2,"18-24",1.2,5.8,32,.090,.55,8.50,.250,.50,1.10,.85,8.0,"strawberry",9,60,"Runner tips rooted in plugs","Flowers after about six weeks, then fruits for nine months. A new flower takes about four weeks to become a ripe berry","Needs bees or a fan to set fruit. Yield here is near the limit","strawberry"),
("dwarf_tomato","Dwarf cherry tomatoes","Fruit","hall",5,21,50,60,9.0,20.0,"21-25",2.4,6.0,48,.080,.50,4.50,.150,.45,.60,.88,3.0,"vine",12,200,"Seed","Flower to ripe fruit takes about six weeks. Pulled after two months of picking","Too much light for the price","tomato"),
("tomato","High-wire tomatoes","Fruit","greenhouse",5,35,55,240,42.0,22.0,"18-25",2.8,5.8,320,.055,.65,2.60,.025,.30,.25,.92,19.0,"vine",2.5,60,"Grafted seedling","One vine climbs, flowers and fruits for eight months, a truss a week","Needs height and sun, so roof only","tomato"),
("pepper","Sweet peppers","Fruit","greenhouse",8,42,75,230,24.0,22.0,"19-24",2.6,5.9,260,.080,.60,2.60,.030,.30,.25,.92,10.9,"vine",3,60,"Seedling","Fruits come in waves for about eight months","Slow. Flower to red fruit takes two months","tomato"),
("cucumber","Cucumbers","Fruit","greenhouse",3,21,28,84,16.7,22.0,"20-26",2.2,5.8,260,.035,.65,2.00,.022,.30,.25,.92,8.0,"vine",2.5,60,"Seedling","Fast vine, replanted three times a year","Mildew","cucumber"),
("eggplant","Eggplant","Fruit","greenhouse",7,42,45,240,28.0,22.0,"20-26",2.4,5.9,220,.070,.60,2.00,.030,.30,.25,.90,.8,"vine",2.5,60,"Grafted seedling","Fruits for about eight months","Low price","tomato"),
("green_beans","Bush green beans","Fruit","hall",5,7,42,21,2.6,18.0,"20-25",1.8,6.0,45,.090,.45,3.00,.150,.40,.50,.90,1.8,"vine",30,200,"Seed","Flowers in six weeks, picked three or four times, then done","Costs far more light than it earns","est"),
("radish","Salad radishes","Roots","hall",3,0,24,0,3.2,14.0,"17-20",1.6,6.0,16,.050,.60,2.50,.080,.35,.40,.90,.5,"root",250,0,"Seed","Pulled when the root is an inch wide. Leaves are edible too","Cheap in the field","est"),
("baby_carrot","Baby carrots","Roots","hall",8,0,60,0,4.2,15.0,"17-21",1.7,6.0,28,.110,.65,2.20,.070,.35,.40,.90,8.0,"root",400,0,"Seed","Pulled young. Flowers in its second year","Two months for a cheap crop","est"),
("baby_beet","Baby beets","Roots","hall",5,10,40,0,2.8,15.0,"17-21",1.8,6.2,26,.120,.60,2.50,.080,.35,.40,.90,.5,"root",120,800,"Seed cluster","Pulled at golf-ball size, sold with leaves","Cheap in the field","est"),
("green_onion","Green onions","Roots","hall",7,28,35,0,3.6,14.0,"17-21",1.8,6.0,34,.080,.80,4.00,.090,.40,.60,.90,1.0,"grass",500,1550,"Seed cluster","Pulled whole, or cut and left to regrow once","Long nursery stay","est"),
("potato","Potatoes on mist","Roots","hall",0,28,100,0,9.0,25.0,"16-20",1.8,5.8,75,.200,.75,.50,.030,.20,.10,.92,45.0,"root",12,100,"Tissue-culture plantlets","Tubers swell after about six weeks, when days are short. Leaves die back","Price is a tenth of what the light costs","staple"),
("oyster","Oyster mushrooms","Mushrooms","mushroom",0,14,10,18,8.0,0.3,"14-18",0,6.5,14,.100,1.0,5.00,.070,1.60,.70,.90,.15,"mushroom",25,0,"Bought blocks full of living threads","Two flushes from one block, then the block is compost","Spores bother lungs. Needs its own air","mushroom"),
("lions_mane","Lion's mane","Mushrooms","mushroom",0,21,12,20,6.5,0.3,"16-20",0,6.0,14,.100,1.0,8.00,.080,1.80,.90,.88,.05,"mushroom",25,0,"Bought blocks","Two flushes, then compost","Bruises easily","mushroom"),
("shiitake","Shiitake","Mushrooms","mushroom",0,60,10,45,9.0,0.3,"14-18",0,5.5,10,.120,1.0,6.00,.080,1.80,.70,.90,.12,"mushroom",25,0,"Bought blocks, browned for two months","Three flushes after a soak in cold water","Block takes two months to get ready","mushroom"),
("viola","Edible flowers","Specialty","hall",10,28,30,60,1.5,14.0,"16-20",1.5,5.8,18,.110,.35,60.0,1.20,3.00,6.00,.80,.002,"flower",60,800,"Seed","Picked daily for two months","A tiny market. One rack could fill it","est"),
("edamame","Edamame","Staples test","hall",5,7,65,0,1.6,20.0,"22-26",1.8,6.2,60,.280,.35,3.00,.060,.40,.50,.90,.2,"vine",30,200,"Seed","Picked green, before the beans dry","Ten weeks of light for one picking","est"),
("wheat","Wheat","Staples test","hall",3,0,75,0,.86,25.0,"20-23",2.0,6.0,55,.880,.42,.12,.010,.05,.05,.98,130.0,"grass",1200,0,"Seed","Cut when the grain is dry","Shown to prove the point: staples belong in fields","wheat"),
]
C = {r[0]: dict(zip(KEYS, r)) for r in LIB}
SRC = {
 "lettuce": ("Cornell: 35 days from seed to a 5 to 6 oz head at 17 mol of light; University of Kentucky: 2 to 6 kg a m2 a cycle", "https://cea.cals.cornell.edu/files/2019/06/GPNOctober2016_LeafyGreens.pdf"),
 "spinach": ("Cornell and NYSERDA: harvest 14 days after sprouting; root rot has held back commercial spinach", "https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Publications/Research/Environmental/Center-Excellence-Controlled-Environment-Agriculture-Tech-Education-Research.pdf"),
 "babyleaf": ("Cornell lists these as good baby-leaf crops for water growing; days and weights are estimates", "https://cea.cals.cornell.edu/files/2019/06/GPNOctober2016_LeafyGreens.pdf"),
 "micro": ("Utah State: 6 to 16 days to harvest, by crop. Weights follow a Johnny's Seeds tray trial, about 11 oz a tray for radish", "https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens"),
 "herbs": ("Produce Grower: three-week seedlings, then harvest 3 to 4 weeks after transplanting", "https://producegrower.com/article/hydroponic-production-primer-improve-culinary-herb-yields"),
 "strawberry": ("Indoor trial of Albion: 16-hour days brought flowers 17 to 21 days sooner than 12-hour days", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9965992"),
 "tomato": ("University of Kentucky: vines run 8 to 11 months, 2 to 3 plants a m2", "https://ccd.uky.edu/sites/default/files/2026-06/ccd-sp-21_highwiretoms_accessible.pdf"),
 "cucumber": ("Alabama Extension: first harvest as soon as 7 weeks from seed, then 12 weeks of picking", "https://www.aces.edu/blog/topics/crop-production/greenhouse-cucumber-production/"),
 "mushroom": ("Cornell Small Farms: oyster on sawdust fills its block in 10 to 20 days, shiitake in 42 to 84", "https://smallfarms.cornell.edu/guide/seven-stages-of-cultivation-4-7/"),
 "wheat": ("Asseng and others, 2020: huge yields are possible indoors but unlikely to compete on price", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7430987"),
 "staple": ("Estimate, held under the light limit", ""), "est": ("Estimate, held under the light limit", "")}
CLEAN = 1; HALL_M2 = W*D                                                     # a day to wash and reset; floor area of one hall
RACK_H = 8.5; METRO = 19.9e6; SHARE = .05                                    # usable rack height; people in the New York metro area; the most of one metro food habit a single farm could hope for
TRAY_M2 = .72; KWH = .135; WAGE = 31.0; FREIGHT = .42; SGA = .09; CHARGE = .085; ONCOST = 1.288   # a 0.6 x 1.2 m tray; own-plant power, wage, freight a lb, overhead share of sales, yearly charge on capital, soft cost and contingency
LIMIT = 1.10                                                                 # grams of dry plant a mol of light, about the best sustained by leafy crops with extra CO2
def tiers(c):
    if c["place"] == "greenhouse": return 1
    if c["place"] == "mushroom": return 4
    return min(TIERS, int(RACK_H/max(.50, (c["height"]+24)/100)+1e-9))
def area(c): return f.GH_CROP if c["place"] == "greenhouse" else RACK_M2*tiers(c)   # growing surface of one hall, one mushroom floor, or half the roof greenhouse
def cycle(c): return c["first"]+c["window"]+CLEAN                             # days a tray place is taken
def stages(c):
    m = c["group"] == "Mushrooms"; L_ = [("Sprouting in the dark", c["germ"]), ("Threads filling the block" if m else "Nursery", c["nursery"]), ("First mushrooms forming" if m else "Growing under lamps" if c["place"] != "greenhouse" else "Growing on the roof", c["first"]), ("Picking", c["window"]), ("Washing and resetting", CLEAN)]; return [(n, d) for n, d in L_ if d]
def model(c):
    """One full unit of the crop for a year."""
    a = area(c); turns = 365/cycle(c); y = turns*c["kg"]; kg = a*y; lb = kg*f.LB; sold = lb*c["sold"]; mol = c["dli"]*365; green = c["place"] == "greenhouse"; shroom = c["place"] == "mushroom"
    lamp = (f.lamp_kwh("tomato") if green else mol*1e6/f.HIT/f.PPE/3.6e6)    # kWh a m2 a year
    kwh = a*lamp*1.30+(kg*2.5 if shroom else 0)                              # fans, pumps and the electric part of cooling add about 30%
    rev = sold*c["price"]; cost = dict(packing=sold*(c["pack"]+FREIGHT), inputs=lb*c["inputs"], labor=kg*c["labor"]*WAGE, power=kwh*KWH, overhead=rev*SGA); left = rev-sum(cost.values())
    shell = (150*GH_M2/2*SF if green else 430*HALL_M2*SF if shroom else 620*HALL_M2*SF); gear = (350*a if green else 500*a if shroom else a*1150*(.6+.4*c["dli"]/13.25)); cap = (shell+gear)*ONCOST; foot = GH_M2/2 if green else HALL_M2
    rue = None if shroom or c["group"] == "Microgreens" else y*1000*c["dm"]/c["hi"]/mol
    cap_lb = c["eat"]*METRO*SHARE
    return dict(area=a, tiers=tiers(c), days=c["germ"]+c["nursery"]+c["first"], cycle=cycle(c), turns=turns, y=y, kg=kg, lb=lb, sold=sold, kwh=kwh, kwh_kg=kwh/kg, rev=rev, cost=cost, left=left, left_m2=left/foot, capital=cap, after=left-cap*CHARGE, after_m2=(left-cap*CHARGE)/foot, rue=rue, light_ok=rue is None or rue <= LIMIT, market=cap_lb/sold, foot=foot)
def nursery_m2(c, units):
    """Nursery tray area kept busy to feed that many halls."""
    if not c["nursery"] or not c["nurs_density"] or c["group"] == "Mushrooms": return 0.
    return area(c)*units/cycle(c)*c["density"]/c["nurs_density"]*c["nursery"]*1.05
NURSERY = 1260.0                                                             # m2 of seedling shelf on level 3, five tiers
PLAN = {"baby_lettuce": 2.75, "head_lettuce": 2.5, "spinach": 1, "baby_kale": .5, "arugula": .5, "bok_choy": .4, "chard": .2, "mustards": .15, "cilantro": .4, "parsley": .25, "basil": .15, "dill": .1, "mint": .1}     # the nine halls as the pro forma plants them, none past what the region would buy
def mix(plan):
    R = [(k, u, model(C[k])) for k, u in plan.items() if u]; g = [(k, u, m) for k, u, m in R if C[k]["group"] == "Greens"]; T = dict(halls=sum(u for _, u, _ in R), sold=sum(u*m["sold"] for _, u, m in R), rev=sum(u*m["rev"] for _, u, m in R), left=sum(u*m["left"] for _, u, m in R), after=sum(u*m["after"] for _, u, m in R), gwh=sum(u*m["kwh"] for _, u, m in R)/1e6, nursery=sum(nursery_m2(C[k], u) for k, u, _ in R))
    T["greens_y"] = sum(u*m["area"]*m["y"] for _, u, m in g)/sum(u*m["area"] for _, u, m in g) if g else 0; T["greens_price"] = sum(u*m["rev"] for _, u, m in g)/sum(u*m["sold"] for _, u, m in g) if g else 0; return T
def best(halls=9., step=.02):
    """Fill the halls with whatever earns most, a fiftieth of a hall at a time, never past what the region would buy."""
    out = {}; H = [(k, model(c)) for k, c in C.items() if c["place"] == "hall"]
    while sum(out.values()) < halls-1e-9:
        ok = [(m["after"], k) for k, m in H if out.get(k, 0)+step <= m["market"]+1e-9 and nursery_m2(C[k], step)+sum(nursery_m2(C[q], u) for q, u in out.items()) <= NURSERY]
        if not ok: break
        out[max(ok)[1]] = round(out.get(max(ok)[1], 0)+step, 2)
    return out
