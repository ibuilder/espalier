"""Writes the business plan, the guide and the readme from docs/figures.json, so no number is typed twice."""
import json, pathlib, sys; sys.path.insert(0, ".")
from espalier import farm as f, program as p, sun
from espalier.sources import FUNDING, THESIS
F = json.load(open("docs/figures.json")); M = F["money"]; E = F["energy"]; W = F["water"]; T = F["town"]; C = F["calories"]; CASE = {n: d for n, d, _ in F["cases"]}; B = json.load(open("docs/build.json")); K = json.load(open("docs/checks.json")); DR = json.load(open("docs/drawings/index.json")); G = pathlib.Path("docs/guide"); G.mkdir(exist_ok=True)
m = lambda v: ("-" if v < 0 else "")+f"${abs(v)/1e6:,.0f} million"; m1 = lambda v: f"${v/1e6:,.1f} million"; n0 = lambda v: f"{v:,.0f}"; pc = lambda v: "none" if isinstance(v, str) else f"{v*100:.1f}%"; ge = round(F["feeds"]["Lettuce and other greens"], -4); sf = sum(v for k, v in F["areas"].items() if k != "greenhouse")*p.SF
def table(h, rows, right=()): return "| "+" | ".join(h)+" |\n| "+" | ".join("---:" if i in right else "---" for i in range(len(h)))+" |\n"+"\n".join("| "+" | ".join(map(str, r))+" |" for r in rows)+"\n"
SRC = dict(usda="https://ers.usda.gov/publications/113622", cbpp="https://www.cbpp.org/blog/food-insecurity-remained-high-in-2024-administration-ends-data-collection-before-snap-cuts", nassau="https://lilifepolitics.com/?p=22761", li="https://patch.com/new-york/hauppauge/food-demand-li-cares-pantries-has-increased-30-2023-org", town="https://nlc.org/wp-content/uploads/2024/10/NLC100-Brief-1-Final-1.pdf", census="https://www.census.gov/library/stories/2020/05/america-a-nation-of-small-towns.html", veg="https://ers.usda.gov/data-products/charts-of-note/112836", lettuce="https://www.expanamarkets.com/insights/article/us-fresh-vegetable-consumption-declines-in-2024/", state="https://datarootlabs.com/blog/state-of-vertical-farming-2027", acres="https://verticalfarming.blog/80-acres-farms-shuts-down/", review="https://link.springer.com/article/10.1007/s13593-025-01055-w", energy="https://arpi.unipi.it/handle/11568/1297547", price="https://agfundernews.com/behind-the-greens-why-hydroponic-lettuce-is-not-competitive-yet", share="https://producebusiness.com/the-state-of-controlled-environmental-agriculture/", chp="https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/CHP_Reciprocating_Engines.pdf", psc="https://greencalculus.com/data/pseg-long-island-electricity-rates/", gas="https://commercialenergyadvisors.com/states/new-york/", rlb="https://www.irecruit.co/guides/high-rise-construction-cost", fmi="https://www.fmi.org/our-research/supermarket-facts", led="https://www.nature.com/articles/s41438-020-0283-7", glass="https://core.ac.uk/works/17488033", diffuse="https://edepot.wur.nl/692982", credits="https://www.grantthornton.com/insights/alerts/tax/2025/insights/energy-incentives-under-obbba-what-you-need-to-know", solar="https://www.seia.org/initiatives/finance-tax", mush="https://extension.psu.edu/specialty-mushrooms-on-the-rise-insights-from-the-2025-usda-report", numc="https://en.wikipedia.com/wiki/List_of_tallest_buildings_on_Long_Island", imports="https://ers.usda.gov/sites/default/files/_laserfiche/outlooks/114097/VGS-378.pdf?v=77857")
SRC.update(nrel="https://www.nrel.gov/docs/fy18osti/70433.pdf", ordin="https://semspub.epa.gov/work/02/112793.pdf", plume="https://pubs.usgs.gov/wri/1990/4182/report.pdf", aero="https://foodinstitute.com/focus/aerofarms-unveils-worlds-biggest-aeroponic-smart-farm/", aerojobs="https://foodinstitute.com/?p=533284", nassaupop="https://www.census.gov/quickfacts/nassaucountynewyork", fmi2="https://fmi.org/our-research/food-industry-facts", dec="https://dec.ny.gov/environmental-protection/water/water-quantity", townwater="https://ecode360.com/15509137", nassewer="https://www.nassaucountyny.gov/1882/Wastewater-Management-Program", sewfee="https://www.nassaucountyny.gov/1874/Permits-Fees", tower="https://www.energy.gov/node/849241", sole="https://static1.squarespace.com/static/5b72eb5b8ab7222baffc8dbb/t/5d52bd9788d42a0001983acd/1565703580238/What+Does+Your+Water+Cost_+2019+CCE+8_9final+%28002%29.pdf", geo="https://dec.ny.gov/environmental-protection/water/water-quantity/water-well-contractor-program")
from espalier import crops as cr
ret = lambda v: "Loses money" if isinstance(v, str) or v < 0 else f"{v*100:.1f}%"; pc = lambda v: "Loses money" if isinstance(v, str) else f"{v*100:.1f}%"; HELP = CASE["Grants cover 40%, loan covers 35% at 5.25%"]; BESTC = CASE["Best case: 15% grants, 5.25% loan, 82.5 kg, $7.05, $800 racks"]; OLD = CASE["First version of this plan: 82.5 kg, $7.05 a lb"]
TF = json.load(open("docs/town-figures.json")); TM = TF["money"]; TC = {n: d for n, d, _ in TF["cases"]}; TE = TF["energy"]; TW = TF["water"]; TS = TF["sizes"]; M["town"], M["townp"], M["townst"], M["towngh"] = TM["cost"], TM["pp"], TS["rack"], TS["greenhouse"]
CR = F["crops"]; CM = CR["model"]; MX = CR["mix"]; MB = CR["bestmix"]; LET = CASE["Almost all lettuce"]; mon = lambda v: ("-" if v < 0 else "")+(f"${abs(v)/1e6:.1f} million" if abs(v) >= 95e3 else f"${round(abs(v), -3):,.0f}")
assert M["dscr"] < LET["dscr"] < 1 and isinstance(M["irr"], str) and HELP["irr"] < 0 and HELP["dscr"] > 1.25 and not isinstance(BESTC["irr"], str) and CASE["Staffed at AeroFarms' Virginia rate"]["noi"] < 0; ARO = f"${-CASE["Staffed at AeroFarms' Virginia rate"]["noi"]/1e6:.0f} million"; paying = [k for k in cr.C if CM[k]["after"] > 0]; wins = [cr.C[k]["name"].lower() for k in paying if CM[k]["market"] >= .5]
HR = lambda a, b: f"{(F['jobs']['own']-F['jobs']['by']['Farm'])*b+F['jobs']['by']['Farm']*a:.0f}"
K3 = lambda v: f"{round(v, -3):,.0f}"; mg = lambda ml: f"{ml/3.785:.1f}"; DAY = lambda ml: f"{round(ml*1e6/365/3.785, -2):,.0f}"
PR = F["produce"]; PT = PR["total"]; PC = PR["crops"]; J = F["jobs"]; BJ = F["build"]; LQ = F["labor"]; PL = F["water_plain"]; PN = F["water_nowell"]; k2 = lambda v: f"{round(v, -2):,.0f}"; mm = lambda v: f"{v/1e6:.1f} million"
L = lambda k, t: f"[{t}]({SRC[k]})"
hungry = M["foodlb"]/28.6
PLAN = f"""# Espalier business plan

A 151 m farm tower with a supermarket and marketplace at its feet. Concept, December 30, 2026.

## The short version

- **What it is.** Nine growing halls stacked in a tower, a greenhouse on the market roof, and a supermarket, marketplace and food hall at street level. It sits on four acres.
- **What it grows.** {M['sold']/1e6:.1f} million lb of food a year, mostly salad greens. That covers the greens of about {n0(ge)} people.
- **What it costs.** {m(M['t26'])} in 2026 dollars, or {m(M['tc'])} to fund by 2032 with price growth and interest.
- **What it earns.** About {m(M['noi'])} a year in operating profit once full, before loan payments. That is {pc(M['yoc'])} of its cost.
- **The catch.** That covers only {M['dscr']*100:.0f}% of the loan payment, so the tower cannot be built with a normal loan. Greens would have to net ${M['be2']:.2f} a lb, not ${M['price']:.2f}, to pay it.
- **What could change that.** If grants paid 40% of the cost and a 5.25% loan covered 35%, the farm could pay its loan, but owners would still get back slightly less than they put in. If everything goes right at once, owners earn {pc(BESTC['irr'])} a year.
- **How we know.** Every pound comes from adding up the crop list one crop at a time. An earlier version used a published average for all greens and showed about twice the profit. See [Crops](crops.html).
- **The advice.** Start with one test hall in a rented warehouse. Do not build the tower on these numbers.

## Why do it

**Hunger is real here.** {L('cbpp', 'About 47.9 million Americans')} lived in homes that had trouble getting enough food in 2024, 13.7% of households. For homes with children it was 18.4%. That was the government's last yearly count. In Nassau County, {L('nassau', 'an estimated 107,760 people')} faced it in 2023, up from 97,520 a year before.

**But hunger is mostly about money, not lettuce.** America grows enough food. People go without because they cannot pay for it. A tower that only sells $4 salad boxes helps nobody who is hungry. So 10% of the greens, about {M['foodlb']/1e6:.1f} million lb a year, go to food banks at cost. That matches the greens of {n0(round(hungry, -3))} people, and it costs the farm {m1(M['foodcost'])} a year in sales it gives up. A food bank depot with its own dock is built into the ground floor.

**Our vegetables travel far.** Imports made up {L('imports', "about a third of the country's vegetables")} in 2025, and more for tomatoes and cucumbers. Growing near shoppers cuts days off the trip. It does not cut the carbon, because lamps use more energy than trucks.

## What it takes to feed an average town

The average American city or town had {L('town', 'about 11,000 people')} in 2020. {L('census', 'Three in four')} have fewer than 5,000.

{table(['Food', 'Lb a person a year', 'Growing surface needed', 'In this tower'], [(k, v['lb'], f"{n0(v['m2'])} m²", f"{v['floors']*100:.0f}% of one {'greenhouse half' if v['crop'] in ('tomato', 'pepcuc') else 'hall or floor'}") for k, v in T.items()], (1, 2))}
**One tall hall grows the greens for {1/T['Lettuce and other greens']['floors']:.1f} average towns.** A town does not need a skyscraper. It needs a low building with about {n0(round(M['townst'], -2))} m² of racks and {n0(round(M['towngh'], -2))} m² of greenhouse. We [designed one](town.html). It costs about {m1(M['town'])}, or ${n0(round(M['townp'], -1))} a person, once.

**Nobody should grow a whole diet under lamps.** Every calorie for one person would take about {C['kwh_day']:.0f} kWh a day, ${C['cost']:.0f} of power at Long Island prices. For the town that is {C['mw']:.0f} megawatts, day and night. Grain, beans, potatoes, onions and most fruit stay in fields. The marketplace buys them from regional farms.

## What it sells

{table(['Crop', 'Sold, lb a year', 'People it covers'], [(c['name'], n0(round(c['sold'], -3)), k2(c['people'])) for c in PC.values()], (1, 2))}
That is {k2(PT['day'])} lb a day. Grocers alone would take about {n0(round(PT['packs_day'], -3))} five-ounce packs a day, so sales matter as much as growing. The greens equal {PT['nassau']*100:.0f}% of what Nassau County eats.

### Which crops earn their space

We modeled {len(cr.C)} crops from seed to harvest. After paying for the hall and its racks, these come out ahead and could sell at least half a hall: {', '.join(wins)}. Microgreens earn more per square metre, but the region would buy only a few racks. Bok choy, most herbs, berries and all root crops lose money once they pay for their space. [Watch each one grow and plan the halls](crops.html).

## The building

{table(['Part', 'What is there'], [('Two basements', 'Water tanks, cold store, water treatment, a small fish hall'), ('Ground floor', 'Supermarket, 18-stall marketplace, food bank depot, docks, engine room'), ('Second floor', 'Food hall, teaching kitchen, community hall, packing hall'), ('Podium roof', f"{n0(round(p.GH_M2, -1))} m² greenhouse for tomatoes, peppers and cucumbers"), ('Tower, floors 3 to 4', 'Nursery, mechanical floor'), ('Tower, floors 5 to 23', 'Nine tall growing halls: eight of greens, one of herbs, with a mechanical floor between'), ('Tower, floors 24 to 26', 'Strawberries, mushrooms, leased crop lab'), ('Top', 'Restaurant, lookout, rooftop plant')])}
**It can become something else.** Each 10 m hall can take one new floor and become two lab or school floors, or two new floors and become three levels of homes. The brackets, blocked doorways and floor strength are built in from the start, and the wall panels unhook. Drawing A-601 shows how.

## The market

- Indoor-grown salads are {L('share', 'up to 5% of the national retail market and over 15% in the Northeast')}, by one trade estimate.
- Local greenhouse packs sold for {L('price', '$10 to $16 a lb on the shelf')} in a trade survey. The plan nets $7.16 a lb from grocers for the mixed crop list, and ${M['price']:.2f} on average across all buyers.
- The average American has {L('lettuce', '28.6 lb of lettuce')} available a year.
- **Buyers, in order:** two or three grocery chains, one food-service distributor, the store downstairs, schools and hospitals.

**Rivals.** Greenhouses are the real competition. They use free sun and cost far less to build. Gotham Greens and Little Leaf Farms sell across the Northeast from greenhouses.

## Why others failed, and what is different

AppHarvest, AeroFarms, Bowery and Plenty all closed or went through bankruptcy between 2023 and 2025. {L('acres', '80 Acres Farms')}, long held up as the one that worked, shut in August 2026. One industry review found {L('state', 'no vertical farm with independently confirmed profit')} in 2026.

{table(['What sank them', 'What this plan does'], [('Built big, sold later', 'Test hall and signed contracts come before design money'), ('Bought all power at retail', f"Three gas engines make {E['chp']/E['total']*100:.0f}% of the power and drive {E['absorption']/E['cooling']*100:.0f}% of the cooling"), ('Priced greens as a luxury with no plan for a price war', f"Covers its running costs down to ${M['be']:.2f} a lb"), ('One-use buildings', 'Halls convert to labs, schools or homes'), ('Venture money that needed fast growth', 'Slow money: bonds, grants, long loans, rents from the market')])}
That is a better plan, not a proof. **A skyscraper is still the most expensive way to do this.** The same racks in a tall warehouse would cost {m(M['wtot'])} and earn {pc(M['wyoc'])} on cost. The tower only wins on money if land costs more than about {m(M['wland'])} an acre. Its case is a dense place with no land, plus the street life, jobs and teaching a warehouse cannot offer.

## Power

{table(['Choice', 'Answer'], [('Own power plant', f"Yes. Grid power is about 18.5 cents a kWh here. Engines and their free cooling save {m1(M['energyg']-M['energy'])} a year and pay back in about {M['pay']:.0f} years"), ('Solar', f"Yes, on awnings, roof and parking. It covers only {E['pv']/E['total']*100:.0f}%"), ('Wind', 'No. In the thesis it took a third of hard cost for 2% of on-site power'), ('Fuel cells', 'Get bids. They earn a 30% federal credit'), ('Power over data cable (PoE)', 'Yes for room lights, sensors, cameras and doors. No for grow lamps, where it wastes about twice as much power')])}
**Carbon is the weak point.** The engines give off about {n0(round(E['co2_chp'], -2))} metric tons of CO2 a year. The engine room is sized so clean power can replace it.

## Water and sewer

{table(['', 'Gallons a day'], [('City water bought', K3(W['gpd'])), ('Pumped from a small well, for the roof coolers', K3(W['well']*1e6/365/3.785)), ('Sent to sewer', K3(W['sewer_gpd']))], (1,))}
- **Coolers.** Twelve hybrid roof coolers run dry in cool weather. With plain cooling towers and no well the building would buy {K3(PL['gpd'])} gallons a day.
- **Do they pay?** The well does. The coolers do not. They are there so the water district can say yes.
- **Approvals.** The well stays at the 45 gallons a minute the state allows without its permit, but the county and town must still agree. The sewer needs a county discharge permit.
- **Cost.** About ${M['waterc']/1e6:.2f} million a year, an estimate.

## Money

{table(['', 'Base plan'], [('Cost, 2026 dollars', m(M['t26'])), ('Total to fund, with growth and interest', m(M['tc'])), ('Sales in a full year, 2026 dollars', m(M['sales'])), ('Operating profit in a full year, 2026 dollars', m(M['noi'])), ('Profit over cost', pc(M['yoc'])), ('Return on the whole project, a year', pc(M['pirr'])), ('Return to owners, a year', ret(M['irr'])), ('Profit over loan payment, 2037', f"{M['dscr']:.2f}x"), ('Greens price needed to pay the loan', f"${M['be2']:.2f} a lb")], (1,))}
A loan payment figure below 1.00x means the farm cannot pay its loan.

### What changes the answer

{table(['Case', 'Profit a year', 'Profit over cost', "Owners' return"], [(n, m(d['noi']), pc(d['yoc']), "Loses money" if isinstance(d['irr'], str) or d['irr'] < 0 else pc(d['irr'])) for n, d, _ in F['cases']], (1, 2, 3))}
Three things decide it: the price of greens, the yield, and the cost of racks. The [workbook](espalier-pro-forma.xlsx) is live. Change a blue number and every sheet follows.

### Where the money could come from

{table(['Source', 'Could cover', 'Status'], [r[:3] for r in FUNDING])}
Nothing is funded and nobody has been asked.

## Steps

{table(['When', 'Step', 'Go on only if'], [('2027 to mid-2028', 'Test hall in a rented warehouse', f"Yield times price beats the plan by a fifth: greens near ${M['be2']:.2f} a lb at {MX['greens_y']:.0f} kg a m², or cheaper at higher yields"), ('2027 to 2029', 'Contracts, land, rezoning, utility letters', 'Most of the greens are under contract'), ('2028 to 2029', 'Design and full-scale fire test of loaded racks', 'The fire official accepts tall halls'), ('2030', 'Close the loan, dig', 'Costs hold within 10%'), ('2033', 'Market opens, first halls planted', ''), ('2036', 'Full harvest', '')])}
## People and jobs

{table(['', 'Full-time jobs'], [('Farm crews', f"{J['by']['Farm']:.0f}"), ('Growers, food safety, sales, technicians, management', f"{J['by']['Farm office']:.0f}"), ('Plant operators, repairs, security, teaching', f"{J['by']['Building']:.0f}"), ('Supermarket, stalls, kitchens, lab, food bank', f"{J['by']['Tenants']:.0f}"), ('Delivery drivers', f"{J['by']['Contractors']:.0f}"), ('**Total**', f"**{J['total']:.0f}**")], (1,))}
Building it takes about {BJ['craft_hours']/1e6:.2f} million craft hours, an average of {round(BJ['avg'], -1):.0f} workers on site for four years.

**The crew size is the weakest number in this plan.** It needs each worker to be {LQ['ratio']:.1f} times as productive as the plan for {L('aero', "AeroFarms' Virginia farm")}. At their rate the farm would need about {round(LQ['need'], -1):.0f} people, and it would lose about {ARO} a year before any loan payment. The test hall must prove it.

Hire the head grower, the food safety lead and the sales lead during the test hall.

## Main risks

{table(['Risk', 'What we do about it'], [('Greens price falls 15%', f"The plan already falls short of its loan, and profit would drop to {m(CASE['Greens price 15% lower']['noi'])}. Fix prices in contracts before building"), ('Yield comes in low', f"At 20% less, profit is {m(CASE[[c for c in CASE if c.startswith('Yield 20% lower')][0]]['noi'])}. Grow more lettuce, sign higher prices for the rest, and prove both for a year in the test hall"), ('The farm needs more workers than planned', 'Time every task in the test hall. Buy the cranes and packing line only after that'), ('Fire rules block 17-tier halls', 'Test first. Fallback is 5 m halls, which lose money at high-rise prices'), ('Power, gas, water or sewer cannot serve the site', 'Letters from all four before land'), ('The town says no to a tower', f"The tallest building in the county is {L('numc', '91 m')}, in the same hamlet. This one is 151 m. Look at denser towns too"), ('Plant disease', 'Halls are sealed from each other; water loops are split by mechanical floor')])}
## What has not been done

No architect, engineer, code official, grower, lender or buyer has reviewed this. The parcel is made up. Prices marked as estimates in the workbook are judgment. This is not investment advice.
"""
pathlib.Path("docs/business-plan.md").write_text(PLAN)
PAGES = [("01-overview", "Overview", f"""The name comes from espalier, the old craft of training fruit trees flat against a wall. This tower does the same to a farm.

{table(['', ''], [('Height', '151 m, as tall as 30 storeys'), ('Floor area', f'{n0(sf)} sq ft, plus the roof greenhouse'), ('Growing surface', f"{n0(sum(F['canopy'].values()))} m², {sum(F['canopy'].values())/4047:.0f} acres, on a four-acre site"), ('Food sold', f"{M['sold']/1e6:.1f} million lb a year"), ('Power', f"{E['total']:.0f} million kWh a year"), ('Cost', m(M['t26'])+' in 2026 dollars')])}
## How the design got here

1. **First try: ordinary 5 m floors.** Seven tiers a floor, with tomato floors behind glass near the top. It cost $612 million and earned 3.4% on cost.
2. **Sun study.** Glass walls give a tall hall about a third of the light tomatoes need. The vines moved to the podium roof, where they get nearly all of it in summer.
3. **Tall halls.** Ten-metre rooms with 17 tiers and cranes need half the slabs and far fewer aisles. Growing surface rose by {(sum(F['canopy'].values())/77000-1)*100:.0f}% for about the same money. On the yields we used then, profit over cost doubled, from 3.4% to {pc(OLD['yoc'])}.
4. **Honest yields.** Counting eight kinds of greens one by one, instead of using one published average, cut profit over cost to {pc(M['yoc'])}.
5. **A way out.** Those tall halls also turned out to be the reusable part. One becomes two lab floors or three floors of homes.
"""),
("02-sun-and-glass", "Sun and glass", f"""All sums are for latitude 40.7 north, with typical monthly sunshine for the New York area. Swap in a weather file before real design.

{table(['Face', 'Sun a year, kWh a m²'], [(k, n0(v)) for k, v in F['sun'].items()], (1,))}
- **South wall.** Strongest in winter, when the sun is low. At noon in June only 30% of the sun's strength lands on it.
- **East and west.** Low, hot morning and evening sun. The concrete cores stand here, so it does no harm.
- **Roof.** The best place for plants that need sun. The podium roof lies south of the tower, clear of its shadow.

## Which glass

The value below is the lamp power a square metre saves in a year, less heat lost and heat to be removed, before the cost of the glass.

{table(['Skin', 'On the greenhouse roof', 'On a hall wall'], [(g, f"${b:,.0f}".replace("$-", "-$"), f"${0 if abs(a) < .5 else a:,.0f}".replace('$-', '-$')) for g, a, b in F['glass']], (1, 2))}
- **Greenhouse roof:** double low-iron glass with a diffuse, anti-reflective surface and a laminated inner pane. Dutch tests found such glass can pass {L('glass', '83 to 85% of scattered light')}, as much as old single glass, with about half the heat loss. Diffuse glass also {L('diffuse', 'raises yield')}.
- **Growing halls:** no windows, apart from a narrow slot so people can see in. Sun reaches only the first half metre of rack, and brings heat.
- **South side of the halls:** solar awnings at 35 degrees.
- **Market, lab, restaurant:** ordinary low-e office glass.
"""),
("03-growing", "Growing", f"""{table(['Crop', 'Yield, kg a m² a year', 'Tiers', 'Why this number'], [(c['name'], c['y'], c['tiers'], c['why']) for c in f.CROPS.values()], (1, 2))}
## Is hydroponics worth it?

For leafy greens in a building, yes.

- **Water.** A 2025 review puts lettuce at {L('review', 'about 140 g grown per litre')}, or 7 litres a kg. Here the crops breathe out {W['transpired']:.0f} million litres a year and the cooling coils catch about {W['condensate']:.0f} million of it for reuse.
- **Weight.** No soil means racks average {5.1} kPa across the hall, well under the floor's 12.
- **Cleanliness.** No soil pests, so no need for the pesticides the thesis worried about.
- **The price is power.** Published farms use {L('energy', '10 to 18 kWh a kg')}. This design counts on {E['per_kg_greens_grid']:.1f}. That is near the low end.

## Watering

Trays flood for a few minutes, then drain. If a pump fails, roots stay damp for hours. Thin-film and mist systems grow a little faster but kill the crop quickly when they stop. Tomatoes and berries get drip lines.

Fish stay in a teaching hall on their own water. The thesis fed plants from fish tanks. At this size one sick tank could reach nine halls of food.
"""),
("03b-crops", "Crops and life cycles", f"""The model holds {len(cr.C)} crops. Each has its days in the dark, in the nursery, in the hall and in picking, with its light, air, feed, yield, labor and price. [Watch them grow in 3D](../crops.html), or change them in the workbook's Crop library sheet.

{table(['Crop', 'Sprout', 'Nursery', 'To first harvest', 'Picking', 'Crops a year', 'kg per m² a year', 'Light, mol a day', 'Air, °C'], [(c['name'], c['germ'], c['nursery'], c['first'], c['window'], f"{CM[k]['turns']:.1f}", f"{CM[k]['y']:.0f}", c['dli'], c['temp']) for k, c in cr.C.items()], (1, 2, 3, 4, 5, 6, 7, 8))}
The middle columns are days. "To first harvest" counts from the day a plant enters the hall.

## Five kinds of life

- **Cut once.** Lettuce, spinach, microgreens, basil, radish. The tray empties and starts again. Short lives mean more crops a year.
- **Cut and come again.** Mint, chives, parsley, watercress. One planting is cut every few weeks.
- **Fruit for months.** Strawberries, tomatoes, peppers, cucumbers. They pay nothing for two to four months, then bear until they tire.
- **Flushes.** Mushrooms come in two or three waves from one block, then the block is compost.
- **One harvest at the end.** Potatoes, carrots, wheat. Long lives under lamps, for cheap food.

## What pays

{table(['Crop', 'Left after costs', 'After paying for space', 'Most the region could buy'], [(cr.C[k]['name'], mon(CM[k]['left']), mon(CM[k]['after']), f"{CM[k]['market']:,.0f} halls" if CM[k]['market'] >= 10 else f"{CM[k]['market']:.1f} halls" if CM[k]['market'] >= .95 else "a few trays" if CM[k]['market'] < .005 else f"{max(1, round(CM[k]['market']*100))}% of a hall") for k in sorted((q for q in cr.C if cr.C[q]['place'] == 'hall'), key=lambda q: -CM[q]['after'])], (1, 2, 3))}
Each line is one hall for a year. "After paying for space" takes off {cr.CHARGE*100:.1f}% a year on the cost of the hall and racks. The stories below, the power plant and the elevators are not charged to any crop, so real margins are thinner.

The last column assumes one farm could win {cr.SHARE*100:.0f}% of what the New York metro area eats of that crop. For small crops the amount eaten is a guess.

## How it feeds the pro forma

The base plan uses this crop list: **{MX['greens_y']:.1f} kg** of greens per m² a year at **${MX['greens_price']:.2f}** a lb. The first version used one published average, 82.5 kg, for every kind of green. That made the farm look twice as profitable.

{table(['Plan', 'Greens, kg per m²', 'Net price a lb', 'Profit a year', 'Profit over loan payment'], [('Base plan, crop by crop', f"{MX['greens_y']:.1f}", f"${MX['greens_price']:.2f}", m(M['noi']), f"{M['dscr']:.2f}x"), ('Almost all lettuce', f"{MB['greens_y']:.1f}", f"${MB['greens_price']:.2f}", m(LET['noi']), f"{LET['dscr']:.2f}x"), ('First version, one average', '82.5', '$7.05', m(OLD['noi']), f"{OLD['dscr']:.2f}x")], (1, 2, 3, 4))}
Below 1.0 the farm cannot pay its loan. Only head lettuce comes near 82.5 kg here.

## How a yield is checked

A plant turns light into dry matter at a limited rate. Near the best held by leafy crops with extra CO2 is about 1.1 grams per mol of light. So each yield is turned into dry weight, divided by the share of the plant that is sold, and compared with the light it gets. The workbook flags any crop above the limit. Microgreens and mushrooms are left out because seed and block feed them.

## Where the numbers come from

{chr(10).join('- '+(f"[{t}]({u})" if u else t+": beans, roots, onions, flowers and edamame") for q, (t, u) in cr.SRC.items() if q != 'staple')}

Days for lettuce, spinach, microgreens, herbs, vines and mushrooms rest on these. Most yields, prices, labor hours and all market sizes are estimates. A test hall should replace them one by one.
"""),
("04-what-it-feeds", "What it grows and feeds", f"""In a full year the building sells **{mm(PT['sold'])} lb of food**, about {k2(PT['day'])} lb every day.

{table(['Crop', 'Grown, lb', 'Sold, lb', 'Sold a day, lb', 'Servings a year', 'People it covers'], [(c['name'], n0(round(c['grown'], -3)), n0(round(c['sold'], -3)), n0(round(c['day'], -1)), mm(c['servings']), k2(c['people'])) for c in PC.values()]+[('**Total**', n0(round(PT['grown'], -3)), n0(round(PT['sold'], -3)), n0(round(PT['day'], -1)), mm(PT['servings']), '')], (1, 2, 3, 4, 5))}
"People it covers" means everyone in that group could eat as much of that food as the average American does. The groups overlap, so do not add them up.

## The greens, hall by hall

{table(['Crop', 'Halls', 'Sold, lb a year'], [(n, h, n0(round(v, -3))) for n, h, v in PR['plan']], (1, 2))}
Each crop has its own yield, from the [crop model](03b-crops.md). Any hall can switch crops within weeks. No crop gets more space than the region is likely to buy, so lettuce fills most halls.

## Where the greens go

{table(['Buyer', 'Share', 'Lb a year'], [(n, f"{PR['channels'][k]/PC['greens']['sold']*100:.0f}%", mm(PR['channels'][k])) for n, k in (('Grocery chains, packed', 'grocery'), ('Restaurants, schools, hospitals', 'food_service'), ('The supermarket downstairs', 'own_store'), ('Food banks, at cost', 'food_bank'))], (1, 2))}
- **Packs.** Grocers would take about {n0(round(PT['packs_day'], -3))} five-ounce packs a day. That is the real test of this business.
- **Share of the county.** The greens equal {PT['nassau']*100:.0f}% of what {L('nassaupop', "Nassau County's 1.4 million people")} eat. One building cannot win that much of one county, so it must also sell in Queens, Brooklyn and Suffolk.
- **Trucks.** Two or three truckloads leave each day.
- **Food banks.** {mm(PR['channels']['food_bank'])} lb a year. By the usual 1.2 lb a meal that counts as {mm(PT['meals'])} meals, but only by weight.
- **Loss.** About {mm(PT['waste'])} lb is trimmed or unsold each year. It goes to the digester or to compost.

## What it does not feed

Greens are mostly water. Everything sold here holds the full calories of only about {k2(PT['kcal_people'])} people. It gives vitamins and fiber, not a diet.
"""),
("05-water-and-sewer", "Water and sewer", f"""The building buys about **{K3(W['gpd'])} gallons of city water a day**, {W['mgal']:.1f} million a year. A small well pumps about {DAY(W['well'])} more for the roof coolers.

{table(['Use', 'Gallons a day', 'Million gallons a year'], [('Roof coolers', DAY(W['tower']), mg(W['tower'])), ('Farm, new water', DAY(W['farm']), mg(W['farm'])), ('Market, kitchens, staff, visitors', DAY(W['domestic']), mg(W['domestic'])), ('**Total used**', '**'+DAY(W['tower']+W['farm']+W['domestic'])+'**', '**'+mg(W['tower']+W['farm']+W['domestic'])+'**'), ('Less well water', DAY(W['well']), mg(W['well'])), ('Less rain caught and used', DAY(W['rain_used']), mg(W['rain_used'])), ('**Bought from the city**', '**'+DAY(W['city'])+'**', '**'+mg(W['city'])+'**')], (1, 2))}
Reject water from the water-cleaning plant feeds the coolers when they run wet. In cold months some of it goes to the sewer instead, about {DAY(W['spill'])} gallons a day on average.

## Water inside the farm

The plants breathe out {DAY(W['transpired'])} gallons a day. The cooling coils catch about 90% of it, and it goes back to the trays. So the farm needs only {DAY(W['farm'])} gallons of new water a day.

The same crops in a field would take about {W['field']/3.785:.0f} million gallons a year. This building takes {(1-(W['city']+W['well'])/W['field'])*100:.0f}% less, well water included.

## Hybrid roof coolers

Every kilowatt-hour of lamp power ends up as heat. The roof gets rid of {W['reject']:.0f} million kWh of it a year. Plain cooling towers do that by {L('tower', 'evaporating water')}, all year.

The twelve hybrid coolers have a dry coil that works first. Water is sprayed only when the air is too warm. In this model they are all dry below 5 °C and all wet above 22 °C, and shed {F['dry_year']*100:.0f}% of the year's heat without water. A US national lab that tried the idea on its data center {L('nrel', 'halved its water use in the first year')}. Its climate is drier than Long Island's, so test this with a full weather file.

{table(['', 'Plain towers, no well', 'Hybrid, no well', 'Hybrid and well'], [('City water, gallons a day', K3(PL['gpd']), K3(PN['gpd']), K3(W['gpd'])), ('Well water, gallons a day', '0', '0', K3(W['well']*1e6/365/3.785)), ('Sent to sewer, gallons a day', K3(PL['sewer_gpd']), K3(PN['sewer_gpd']), K3(W['sewer_gpd'])), ('Building cost, all in', m1(CASE['Plain cooling towers, no well']['t26']), m1(CASE['Hybrid coolers, no well']['t26']), m1(M['t26'])), ('Operating profit a year', f"${CASE['Plain cooling towers, no well']['noi']/1e6:.2f} million", f"${CASE['Hybrid coolers, no well']['noi']/1e6:.2f} million", f"${M['noi']/1e6:.2f} million"), ("Owners' return a year", pc(CASE['Plain cooling towers, no well']['irr']), pc(CASE['Hybrid coolers, no well']['irr']), pc(M['irr']))], (1, 2, 3))}
**The coolers do not pay for themselves.** They add about {m1(CASE['Hybrid coolers, no well']['t26']-CASE['Plain cooling towers, no well']['t26'])} with design and contingency, and the water they save is worth about the same as the extra fan power. The reason to buy them is supply: a water district is far more likely to say yes to {K3(W['gpd'])} gallons a day than to {K3(PL['gpd'])}.

**The well does pay.** It adds about {m1(M['t26']-CASE['Hybrid coolers, no well']['t26'])} with design and contingency, and saves about ${(M['noi']-CASE['Hybrid coolers, no well']['noi'])/1e3:,.0f},000 a year.

Both have an on and off switch on the Inputs sheet.

## The small well

- **Size.** 45 gallons a minute, the most the state allows on one property {L('dec', 'before it asks for a Long Island well permit')}. It is pumped about four hours in five.
- **Use.** Roof coolers only. It never touches crops, kitchens or taps. Its pipes are separate and marked.
- **Season.** It works hardest from April to October. In winter the coolers need almost no water.
- **County rule.** Nassau's ordinance was written {L('ordin', 'to stop private drinking-water wells where public water is available')}. It does not clearly speak to a cooling well. Ask the county health department and the town water department first.
- **Pollution.** Parts of Nassau's aquifer carry {L('plume', 'industrial solvents')}. A polluted well would put solvents into the air at the roof, and pumping can move a plume. Test before drilling the real well.
- **Fallback.** If the answer is no, city water takes over. The building then buys {K3(PN['gpd'])} gallons a day.

## Where the rest comes from

- **City main.** The {L('townwater', "Town of Hempstead's Department of Water")} serves East Meadow. Its water comes from wells in {L('sole', "Long Island's aquifer")}. An 8-inch main enters from the street.
- **Rain.** The roofs and parking canopies catch about {mg(W['rain'])} million gallons a year. A 700 m³ tank in the lower basement holds it.
- **Condensate.** {mg(W['condensate'])} million gallons a year off the cooling coils, in its own tank.

## Sewer

About **{K3(W['sewer_gpd'])} gallons a day** leaves for the public sewer through an 8-inch line. The rest evaporates or leaves in the food.

{table(['Source', 'Gallons a day', 'What is in it'], [('Cooler drain and winter reject water', DAY(W['blowdown']+W['spill']), 'Minerals, treatment chemicals'), ('Spent nutrient water', DAY(W['bleed']), 'Nitrogen, phosphorus, potassium salts'), ('Restrooms, kitchens, cleaning', DAY(W['domestic']*.95), 'Ordinary sewage; kitchens drain through grease traps')], (1,))}
- **Where it goes.** Nassau County's system, most likely the Cedar Creek plant in Wantagh. Confirm this first. The county's two big plants each treat {L('nassewer', 'about 58 million gallons a day')} and are allowed 70 and 72, so space at the plant is not the problem. The local pipe might be.
- **Permit.** Cooler drain and nutrient water are not household sewage. Expect a county {L('sewfee', 'industrial waste discharge permit')}, a meter and a sampling point.
- **Never to the ground.** Nitrogen is already a problem in the aquifer people drink from. No septic system, no drain field.

## Storm water

Roofs drain to the rain tank. The tank overflow, paving and plaza drain to rain gardens, then an 18-inch storm line. No storm water goes to the sanitary sewer.

## What it costs

About ${M['waterc']/1e6:.2f} million a year for water and sewer together, at $6 and $10 per 1,000 gallons. Both prices are estimates.

These are averages from published rules of thumb, not a plumbing design. Sheets P-201 and M-202 show the flows and the months.
"""),
("06-energy", "Energy", f"""{table(['Use', 'Million kWh a year'], [('Crop lamps', f"{E['lamps']:.1f}"), ('Nursery', f"{E['nursery']:.1f}"), ('Fans and pumps', f"{E['fans']:.1f}"), ('Chillers and roof coolers', f"{E['chillers']:.1f}"), ('Market and building', f"{E['building']:.1f}"), ('Cold rooms', f"{E['cold']:.1f}"), ('**Total**', f"**{E['total']:.1f}**")], (1,))}
The highest load is about {E['peak']:.0f} megawatts. The yearly total is about what 7,000 average American homes use.

## Where the power comes from

{table(['Source', 'Million kWh a year', 'Share'], [('Three gas engines on the ground floor', f"{E['chp']:.1f}", f"{E['chp']/E['total']*100:.0f}%"), ('PSEG Long Island grid', f"{E['grid']:.1f}", f"{E['grid']/E['total']*100:.0f}%"), ('Solar panels', f"{E['pv']:.1f}", f"{E['pv']/E['total']*100:.0f}%")], (1, 2))}
- **Gas.** The engines burn about {E['fuel']/1000:.0f} billion Btu a year, roughly {E['fuel']/1.036/1000:.0f} million cubic feet, from a 6-inch high-pressure National Grid line.
- **Grid.** Two separate 13.2 kV feeds. They cover peaks and engine repairs.
- **Inside.** Power leaves the main switchgear at 13.2 kV. Transformers on two mechanical floors drop it to 480 volts for the lamps.
- **If one engine stops,** the grid covers the gap, or a third of the halls go dark.
- **If both feeds fail,** the engines carry the farm and drop load in steps.
- **If everything fails,** a 1.5 megawatt safety generator runs the fire pump, smoke fans, exit lights, two lifts and water pumps. Crops last about a day in the dark.

## Own power plant

Three 3 MW gas engines run day and night. Performance comes from a {L('chp', 'US Department of Energy fact sheet')}: 40.4% of the fuel becomes power and most of the rest becomes hot water. Absorption chillers turn that heat into {E['absorption']/E['cooling']*100:.0f}% of the building's cooling.

- Own plant, a year, with water and sewer: {m1(M['energy'])}
- All from the grid, a year, with water and sewer: {m1(M['energyg'])}
- Payback on the engines: about {M['pay']:.0f} years

If gas doubles, profit drops to {m(CASE['Gas price doubles']['noi'])}.

## Other sources

Sheet M-301 compares ten. Solar gives {E['pv']/E['total']*100:.0f}%, because a tower has little roof. It also {L('solar', 'missed the July 4, 2026 start date')} for the federal credit. {L('credits', 'Fuel cells still earn 30%')}. A small reactor suited our [undersea station](https://github.com/ibuilder/ondine); it does not suit a suburb.

## Can data cable (PoE) run the lamps?

It can. One port gives up to 71 watts and a square metre of greens needs about {f.lamp_w('greens'):.0f}. But it would take over 15,000 ports a hall, cost more and lose about twice the power of a 480-volt rail. So PoE runs everything small: room lights, cameras, sensors, valves, locks and tills. The lamps run on busway and take orders over the network. Sheet E-102 has the sums.

## Carbon

About {n0(round(E['co2_chp'], -2))} metric tons of CO2 a year, near {E['co2_chp']*1000/sum(F['harvest'].values()):.1f} kg for each kg of food. Field lettuce trucked across the country does better. Clean power is what would change that.
"""),
("07-structure-and-reuse", "Structure and reuse", f"""Concrete frame. Two cores at the ends hold the stairs, lifts and pipes and resist the wind, so the 42 by 28 m hall between them has only six columns.

{table(['', ''], [('Slab', '350 mm, post-tensioned, with drop panels'), ('Floor strength', '12 kPa, 250 lb a sq ft'), ('Full racks', '5.1 kPa on average'), ('Sway at the top in design wind', f"{F['structure']['drift2']:.0f} mm, first-pass estimate"), ('Mat foundation', f"66 by 38 m, 2.8 m thick, {n0(F['foundation']['concrete'])} m³")])}
## Reuse

{table(['Turn a hall into', 'Added floors', 'Load against 12 kPa'], [('Labs, workshops, school', 'One, at 5 m', '8.8'), ('Homes', 'Two, at 3.3 m', 'About 12, right at the limit'), ('Data or cold storage', 'None', 'Check the equipment')])}
Brackets for the first new floor are cast into the outer columns. Doorways at the 5 m level are formed in both cores and blocked up. Wall panels are 3 m cassettes on hooks; glass ones fit the same hooks. Homes also need a light court cut through the slabs, so the cables in the concrete must leave room for it now.

These are hand formulas. A structural engineer must redo them.
"""),
("08-jobs", "Jobs", f"""Once the farm is full, about **{J['total']:.0f} full-time jobs** sit in and around the building. About **{J['own']:.0f}** are on the farm company's own payroll.

{table(['Work', 'Jobs', 'Cost per job, with benefits', 'Employer'], [(n, f"{c:.0f}", f"${w:,.0f}", {'Farm office': 'Farm', 'Building': 'Farm'}.get(who, who)) for n, c, w, who, why in J['rows']]+[('**Total**', f"**{J['total']:.0f}**", '', '')], (1, 2))}
- One job is 1,900 paid hours a year. Shops and kitchens hire part-timers, so more people than this would work here.
- Farm crews cost $31 an hour with taxes and benefits. That is about $24 to $25 in pay.
- Some store and restaurant jobs would move from other businesses nearby. The farm jobs are the clearly new ones.
- We did not count jobs at suppliers, because that needs a regional economic model.

## How they are counted

- **Farm crews** come from hours of work per kg of each crop, the same hours that drive labor cost in the workbook.
- **Supermarket** uses {L('fmi2', 'industry averages')} for sales per square foot and sales per hour worked.
- **Everyone else** is a staffing plan, an estimate.
- The Jobs sheet checks that payroll fits inside the budget lines. It does, with room for parts, marketing and testing.

## The number to doubt

This plan sells about {k2(LQ['ours'])} lb for each farm-company job. AeroFarms' Virginia farm was announced at {L('aero', 'more than 3 million lb a year')} and {L('aerojobs', '158 jobs')}, or about {k2(LQ['theirs'])} lb a job. So this farm must be **{LQ['ratio']:.1f} times as productive per worker**, thanks to cranes, taller halls and packing machines.

If it were staffed at their rate, it would need about {round(LQ['need'], -1):.0f} people. The farm would lose about {ARO} a year before any loan payment. More jobs and a working business pull against each other here. The test hall has to prove the crew size as well as the yield.

## Hiring over time

{table(['Year', 'Farm company jobs', 'What is happening'], [('2032', HR(0, .3), 'Growers, engineers and trainers hired early'), ('2033', HR(.5125, .8), 'Market opens, first halls planted'), ('2034', HR(.775, 1), '70% of full harvest'), ('2035', HR(.925, 1), '90%'), ('2036', HR(1, 1), 'Full')], (1,))}
## Building it

- About {BJ['craft_hours']/1e6:.2f} million hours of craft work, or {round(BJ['craft'], -1):.0f} jobs lasting one year.
- About {round(BJ['avg'], -1):.0f} workers on site on average over four years, and near {round(BJ['peak'], -1):.0f} at the busiest.
- About {round(BJ['pro'], -1):.0f} one-year jobs in design and management.

These come from the labor share of each cost at $115 an hour with benefits. That works out to {BJ['per_sf']:.1f} hours a square foot. Estimates.
"""),
("09-models", "IFC models", f"""Three IFC4 files. [espalier-town.ifc](../ifc/espalier-town.ifc) is the low building for one town. [espalier-crops.ifc](../ifc/espalier-crops.ifc) shows every crop at up to five ages, at real size, with its stage and yield on each plant. [espalier-tower.ifc](../ifc/espalier-tower.ifc) is the building, {n0(B['elements'])} parts on {B['storeys']} levels. All open in Revit, Archicad, Solibri, BlenderBIM or the [viewer on this site](../models.html).

- **Coordinates:** metres. x runs east, y north, z up from the street. The tower's southwest corner is 0, 0.
- **Data:** each part has a `Massing_Espalier` property set with its group, plus loads, areas, watts or ratings. Walls, slabs, columns and doors also carry the standard IFC sets.
- **Systems:** {len(B['systems'])} networks, such as chilled water, nutrient water, sprinklers, lamp power, and data and PoE.
- **Small file:** equal parts share one shape, so 30 storeys fit in 6 MB.

## Checks

- The file passes IFC schema validation and Massing's rule check.
- {n0(K['tested'])} close pairs of services, plant, racks and frame tested: {K['clashes']} collisions. Pipes through walls and slabs are counted as sleeves.
- Growing surface in the model matches the sums within 1%.

The check also tests racks, plant and furniture against the frame. It covers what is modeled. Small pipes, wiring, hangers and controls are not.
"""),
("10-drawings", "Drawings", f"{len(DR)} sheets at 11 x 17. [Download the set](../drawings/espalier-plan-set.pdf). Plans, elevations and sections are cut from the IFC file.\n\n"+table(["Sheet", "Title"], [(f"[{a}](../drawings/{a}.pdf)", b) for a, b in DR])),
("11-thesis", "From thesis to tower", f"""This project starts from Matthew Emma's 2021 Georgetown thesis, *The Conversion of Retail Using the Vertical Farm Method of Indoor Agriculture*. Its last pages look ahead to "a thirty story (or more) size vertical farm". This is that building, with the numbers done again.

{table(['Item', 'Thesis', 'Espalier', 'Why'], THESIS)}
What held up: the site logic, the market downstairs, rain capture, grey water, and the idea that a farm can be a kind of real estate. What did not: the energy sums, the operating costs, and the tenants.
"""),
("12-code", "Code and rebuilding", """| Path | What it holds |
| --- | --- |
| `espalier/program.py` | Site, floors, rooms, rack layout. Change this first |
| `espalier/sun.py` | Sun on every face, by month |
| `espalier/farm.py` | Crops, energy, water, glass, the town |
| `espalier/crops.py`, `cropsheet.py` | Crop library, its economics and its workbook sheets |\n| `espalier/plants.py`, `showroom.py` | How each plant looks at any age, and the crops IFC file |\n| `espalier/people.py` | Produce, buyers, jobs |\n| `espalier/structure.py` | Wind, columns, slab, foundation |
| `espalier/model.py`, `geo.py` | The IFC model |
| `proforma.py` | The workbook, and every what-if run |
| `draw.py` | The drawing set |
| `espalier/town.py`, `town_model.py`, `proforma_town.py`, `draw_town.py` | The one-town building: sums, IFC, workbook, drawings |
| `testroom.py` | The year-long test room: budget, calendar, log and go-or-stop check |
| `tools/` | Web model, pictures, text and site |
| `tests/` | Checks on the sums and the model |

```sh
git clone https://github.com/ibuilder/espalier && cd espalier
git clone --depth 1 https://github.com/ibuilder/massing
pip install -r requirements.txt
export PYTHONPATH=massing/services/data/src:.
python proforma.py            # workbook and docs/figures.json; needs LibreOffice
python build.py               # IFC, a few seconds
python tests/clash.py         # collisions
python tools/export.py        # 3D page
python draw.py                # drawings, about three minutes
python -m espalier.town_model && python proforma_town.py && python tools/export.py town && python tools/town_shot.py && python draw_town.py   # the one-town building
python testroom.py   # the test room workbook; needs the town figures
python tools/text.py && python tools/site.py
python -m pytest tests
```

## Try your own town

- Change `SITE` in `program.py` and the sunshine list in `sun.py`.
- Change gas, power and wage prices on the Inputs sheet.
- Drop halls from the `TOWER` list to make it shorter.
- For a low farm, change `POP` in `town.py`. It sets how much of each crop is grown. If the shelves no longer fit, change `ROWS` and `TIERS` too.
"""),
("13-town", "One-town building", f"""A tower makes no sense for an average town. This is the building that does: a steel barn of {n0(TS['barn'])} m² with a {n0(TS['greenhouse'])} m² greenhouse beside it, on four acres. It grows the greens, herbs, tomatoes, peppers, cucumbers and mushrooms that 11,000 people eat. [See it in 3D](../town.html).

## What it costs, and who pays

{table(['', 'A year, 2026 dollars'], [('Sales', f"${n0(TM['sales'])}"), ('Running costs', f"${n0(TM['out'])}"), ('Set aside to replace lamps, racks and machines', f"${n0(TM['rsv'])}"), ('**Left to help pay for the building**', f"**${n0(TM['net'])}**"), ('Bond payment on the full cost, 30 years at 4.25%', f"${n0(TM['bond'])}"), ('**Town pays**', f"**${n0(TM['gap'])}, or ${TM['home']:.0f} a home**")], (1,))}
It costs {m1(TM['cost'])} to build, about ${n0(round(TM['pp'], -1))} a person, not counting land. The farm just about breaks even, with ${n0(round(TM['net'], -3))} a year to spare. It cannot pay for its own building, much like a library or a pool.

{table(['If this changes', 'Each home pays a year'], [(n, f"${d['home']:.0f}") for n, d in TC.items()], (1,))}
**The main risk is selling the food.** The plan sells everything it grows. No single farm wins every salad in town, so part of it must go to neighboring towns, schools and stores. If a third finds no buyer, the farm loses about ${n0(round(-TC['A third of the food finds no buyer']['noi'], -3))} a year before any bond payment.

## Grants

The USDA Community Facilities program funds [greenhouses and food hubs](https://www.rd.usda.gov/programs-services/community-facilities/community-facilities-direct-loan-grant-program) in rural places of 20,000 people or fewer. Grants can cover [up to 55% in the poorest towns of 12,000 or fewer, and up to 35% in poorer towns of 20,000 or fewer](https://www.rd.usda.gov/programs-services/community-facilities-direct-loan-grant-program/or), if money is available. A suburb inside a metro area would not fit. Smaller USDA local food grants do not pay for buildings, farm equipment or growing. Start with a [test room](14-test-room.md).

## What schools can pay

The plan gives schools a tenth of the greens at $2.50 a lb. That is about what [salad mix costs wholesale in New York](https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2315/2026-07-17/1338595/ams_2315_01586.pdf): $7 to $8 for 3 lb in July 2026. State rules let districts skip formal bids for local vegetables [only at or below wholesale](https://www.counsel.nysed.gov/sites/counsel/files/rulesandregs/terms-114.3-114.4.pdf).

Picking, packing, seed and delivery alone cost about ${(.93+.15)+.43/.9+.075/2.20462*27/.9:.2f} a lb, before the lamps. So school salads are a service the town pays for, not a business. Restaurants and the hospital are still down for $4.59, which nobody has agreed to. If they pay wholesale too, each home pays ${TC['Restaurants and hospital pay wholesale too']['home']:.0f} and the farm falls ${n0(round(-TC['Restaurants and hospital pay wholesale too']['net'], -3))} a year short of replacing its own machines.

## Heat and water

- **Heat.** The lamps give off heat all year. Chillers move it into warm water. In an average year that covers all {TE['heat_need']*1e3:,.0f} thousand kWh the greenhouse still needs after sun and winter lamps. Bitter nights need the backup boiler.
- **Water.** The roofs can catch about {n0(round(TW['fallen'], -2))} m³ of rain a year. The crops need {n0(round(TW['crops'], -2))} m³. City water is about {n0(round(TW['gpd'], -1))} gallons a day, for people, cooking and washing.
- **Power.** {TE['total']:.1f} million kWh a year. Solar makes {TE['pv']/TE['total']*100:.0f}% of it. The rest comes from the grid at 14.5 cents, the US commercial average in July 2026.

## Why these crops

Strawberries are left out because they lose money under lamps. Tomatoes, peppers and cucumbers go under glass because the sun does most of the work. The greenhouse also carries the farm: without it, each home would pay ${TC['No greenhouse']['home']:.0f} instead of ${TM['home']:.0f}.

## An empty store instead

The 2021 thesis put farms in empty big stores. Buying and fixing one at $60 a sq ft would lower the bill to about ${TC['In an empty big store']['home']:.0f} a home. The store needs about 7 m of clear height for 11 shelves, and room in the parking lot for the greenhouse.

## What is checked, and what is not

The IFC file passes the same schema, rule and collision checks as the tower. The steel frame is sized with one hand formula. Nobody has checked local snow, wind, soil, fire rules or prices. Crew hours assume hands and lifts instead of cranes, at 0.075 hours a kg of greens.

[Workbook](../espalier-town-pro-forma.xlsx) · [Drawings, {len(json.load(open("docs/drawings/town-index.json")))} sheets](../drawings/espalier-town-plan-set.pdf) · [IFC](../ifc/espalier-town.ifc)
""")]
R = json.load(open("docs/test-room.json")); RM = R["money"]; RL = R["lines"]; RS = R["shelves"]; k = lambda v: f"${round(v, -3):,.0f}"
PAGES.append(("14-test-room", "Test room plan", f"""Before a town spends {m1(TM['cost'])}, spend about {k(RM['cash'])} to find out if the numbers hold. Rent a room, grow for one school and one shop for a year, and write everything down. The [workbook](../espalier-test-room.xlsx) has the budget, the planting calendar, a weekly log and a sheet that says go, fix or stop.

## The room

- **Size.** About 1,500 sq ft of light industrial space, with a floor drain, 200 amps of power and a loading door.
- **Racks.** Eight racks of four shelves, each 4 by 8 ft. That is {R['area']:.0f} m² of growing surface, low enough to reach from a step.
- **Food.** About {RM['lbweek']:.0f} lb a week. The plan sends 45% to a school, 45% to a shop and 10% to a food pantry. The school's share is one 3 oz salad a week for about 500 children.
- **People.** One full-time grower and a helper for 20 hours a week.

## What it costs

{table(['', '2026 dollars'], [('Set-up, with 15% contingency', k(RM['setup'])), ('Fitting out and practice, five months', k(RM['before'])), ('One counted year', k(RM['year'])), ('Sales in that year, if it goes to plan', '-'+k(RM['sales'])), ('**Cash needed**', f"**{k(RM['cash'])}**"), ('Cash needed if nothing sells', k(RM['dry'])), ('Gear you might sell afterwards', '-'+k(-RM['back']))], (1,))}
The test will not pay for itself. A room this small carries a full salary on {RM['lbweek']:.0f} lb a week. It buys an answer for {RM['share']*100:.0f}% of the price of the building. Almost every price here is an estimate, so get quotes first.

## When

{table(['When', 'What'], [('January to February 2027', 'Sign up a school food director, a shop and a pantry. Meet the fire official, the county and the farm insurer. No partners, no lease'), ('March to May', 'Lease, permits, power, racks, food safety plan'), ('Mid-May', 'First seedlings in the nursery'), ('June 7', 'First plants on the shelves. Eight weeks of practice begin'), ('August 2', 'The counted year starts, a month before school does'), ('End of January 2028', 'Half-year check. The first answer that means anything'), ('End of July 2028', 'Final answer, made public whatever it says')])}
Schools close for about 12 weeks a year. In those weeks the plan sends their share to the pantry.

## What to plant

{table(['Crop', 'Shelves', 'Nursery days', 'Days on the shelf', 'Lb a week'], [(v['name'], v['n'], v['nursery'], v['cycle'], f"{v['lbweek']:.0f}") for v in RS.values()], (1, 2, 3, 4))}
Shelves of the same crop start a few days apart, so there is a harvest every week. The [workbook](../espalier-test-room.xlsx) gives a date for every shelf. Change the start date and they all move.

## What to write down every week

1. **Pounds picked**, before anything is thrown out.
2. **Pounds sold and dollars paid**, for each buyer.
3. **Pounds ordered**, to see how often you ran short.
4. **Hours**, split into planting, picking and packing, cleaning, and everything else. Time the tasks. Do not guess.
5. **The power meter.**

## Go, fix or stop

The workbook puts your results into the town farm's own sums for greens and herbs. The greenhouse stays at plan, because this room cannot test it. The answer counts after 26 weeks.

{table(['Answer', 'What it means'], [('**Go**', 'The town farm would cover its running costs and its replacements. The school and shop want another year, at least 95% of ordered food arrived, no safety test failed, and the fire official will consider tall racks'), ('**Fix and repeat**', 'The farm could stay open but not replace its own lamps and racks, or a buyer said no. Fix the worst number and run 13 more weeks'), ('**Stop**', 'It would lose money every day it is open, or it is unsafe or not allowed')])}
There is almost no margin. If everything else goes to plan, one number alone reaches the edge of "go" here:

{table(['', 'Plan', 'Edge of go'], [('Harvest, kg per m² a year', f"{RM['y']:.1f}", f"{RL['y']:.1f}"), ('Average price per lb', f"${TM['price']:.2f}", f"${RL['p']:.2f}"), ('Direct hours per kg', '0.075', f"{RL['h']:.3f}"), ('Power, kWh per m² a year', f"{R['kwhm']:.0f}", f"{RL['k']:,.0f}")], (1, 2))}
{table(['Try it: if the year goes like this', 'Answer', 'Each home pays'], [(n, a, f"${h:.0f}") for n, a, _, h in R['tries'] if a != 'Too early'], (2,))}
**Watch the hours most.** The town farm's plan allows about {R['area']*RM['y']/52*.075:.0f} hours a week of hands-on work for a harvest this size. A small room will likely take more, because every batch is small. Time each task in steady weeks, and look at whether the hours fall as the crew learns.

## Rules to check first

- **Growing and selling.** New York [does not license the sale of raw farm products](https://agriculture.ny.gov/system/files/documents/2025/03/jurisdictiontable.pdf). Chopping, or mixing ready-to-eat salads, can count as processing and need a license. Sell whole heads and cut leaves unprocessed, and ask the Department of Agriculture and Markets in writing.
- **Food safety.** The federal Produce Safety Rule reaches farms that average [over $25,000 a year in produce sales](https://agriculture.ny.gov/system/files/documents/2021/03/fsma-produce-safety-rule-faq.pdf). This room would pass that. A smaller-farm exemption may apply, but keep the records either way.
- **Schools.** New York pays schools [25 cents a lunch instead of 5.9](https://agriculture.ny.gov/30-percent-initiative) when at least 30% of their lunch food money goes to New York products. That is a good reason for a school to say yes. But districts can skip formal bids only [at or below the wholesale price](https://www.counsel.nysed.gov/sites/counsel/files/rulesandregs/terms-114.3-114.4.pdf), so the plan charges $2.50 a lb. That is less than the greens cost to grow.
- **The building.** Zoning, wiring, fire and drains need local permits. Ask about each before signing a lease.

## Who might pay

We found no farm grant open today that fits, so do not count on one.

- **Northeast SARE Farmer Grants** go [up to $50,000](https://northeast.sare.org/news/grants-up-to-50000-available-for-northeast-farmers/) to test a farming question. The 2027 round closed December 8, 2026. The applicant must be a farmer, so find a partner now for the next one.
- **USDA urban agriculture grants** have [no open round](https://urbanaglaw.org/blog/urban-agriculture-grants/). The federal listing shows [$100,000 to $250,000](https://sam.gov/fal/d3b73f047521469294f31c5afd610f02/view) an award and allows some equipment.
- **USDA local food promotion grants** [do not pay for farm equipment, construction or growing](https://files.simpler.grants.gov/opportunities/68e57d41-a77d-4525-ae33-13f3ee035148/attachments/80bbaa26-b7cc-420f-a04c-122b9669f0e2/AMS_LFPP_NOFO_4-21-26_Final.pdf). They can pay for selling, packing and delivery.
- **Local money.** A school district, hospital, community foundation or college could share the cost and the results.

## What the room cannot prove

- Work on 11-shelf racks. The budget rents a lift and one tall rack for two weeks to time it.
- Greenhouse tomatoes, peppers and cucumbers, which carry much of the town farm's money.
- That a town will buy {n0(round(TM['sold'], -4))} lb a year. One happy shop is not a market.
- Heat sharing, rain water or the price of the building.
"""))
pathlib.Path("docs/guide/README.md").write_text("# Guide\n\n"+"\n".join(f"{i+1}. [{t}]({s}.md)" for i, (s, t, _) in enumerate(PAGES))+"\n")
for s, t, b in PAGES: (G/f"{s}.md").write_text(f"# {t}\n\n{b}")
README = f"""# Espalier

[![check](https://github.com/ibuilder/espalier/actions/workflows/check.yml/badge.svg)](https://github.com/ibuilder/espalier/actions/workflows/check.yml)

A concept for a 151 m farm tower with a supermarket and marketplace at its feet, built to become something else if the farm ever fails. It comes with a full IFC model, {len(DR)} drawings, a live pro forma, a business plan and tested engineering sums, all generated from code through [Massing](https://github.com/ibuilder/massing). Free for anyone to use.

**[See it live](https://ibuilder.github.io/espalier/)**: 3D tower with a sun control, [business plan](https://ibuilder.github.io/espalier/plan.html), [crops growing in 3D](https://ibuilder.github.io/espalier/crops.html), [guide](https://ibuilder.github.io/espalier/guide.html), [IFC viewer](https://ibuilder.github.io/espalier/models.html), [drawings](https://ibuilder.github.io/espalier/drawings.html)

![The tower](docs/cover.jpg)

**Not for construction.** No engineer, architect, grower or lender has reviewed it. The parcel is made up.

## At a glance

{table(['', ''], [('Height', '151 m, as tall as 30 storeys'), ('Growing surface', f"{sum(F['canopy'].values())/4047:.0f} acres stacked on a four-acre site"), ('Food', f"{M['sold']/1e6:.1f} million lb a year, including greens for about {n0(ge)} people"), ('Power', f"{E['total']:.0f} million kWh a year, {E['chp']/E['total']*100:.0f}% from its own gas engines, {E['pv']/E['total']*100:.0f}% from solar"), ('Water', f"{K3(W['gpd'])} gallons a day from the city, {K3(W['well']*1e6/365/3.785)} from a small well, {K3(W['sewer_gpd'])} to the sewer"), ('Jobs', f"About {J['total']:.0f} full-time, {J['own']:.0f} of them on the farm's payroll"), ('Cost', m(M['t26'])+' in 2026 dollars'), ('Operating profit', f"{m(M['noi'])} in a full year, {M['dscr']*100:.0f}% of the loan payment"), ('Return to owners', f"None in the base plan. {pc(BESTC['irr'])} a year if everything goes right")])}
## What we found

- **It covers its running costs, not its loan.** Greens would have to net ${M['be2']:.2f} a lb instead of ${M['price']:.2f}. The same racks in a tall warehouse cost about half as much.
- **An average American town does not need a tower.** [One low building](https://ibuilder.github.io/espalier/town.html) for about {m(M['town'])} would grow its salad vegetables. It pays its own running costs. The town would pay for the building, about ${TM['home']:.0f} a home a year without grants.
- **Lettuce carries the farm.** Of {len(cr.C)} crops modeled from seed to harvest, few pay for their space. The planned list averages {MX['greens_y']:.0f} kg per m² of greens a year.
- **Lamps cannot feed people calories.** A full diet grown indoors would take about {C['kwh_day']:.0f} kWh a person a day.
- **Sun belongs on the roof.** Glass walls bring a stacked hall about a third of the light tomatoes need.
- **An on-site plant pays here.** The farm needs power and cooling around the clock, and engines give both.
- **Hunger is about money.** A tenth of the greens goes to food banks at cost, and the model shows what that costs.

## Guide

{table(['Page', ''], [(f"[{t}](docs/guide/{s}.md)", d) for (s, t, _), d in zip(PAGES, ('Size, numbers and how the design changed', 'Where the sun lands and which glass to use', 'Crops, yields and hydroponics', 'Thirty-seven crops from seed to harvest, and which ones pay', 'Pounds, servings, buyers and how many people it covers', 'How much, from where, the well, the coolers and the sewer', 'Cogeneration, solar, PoE and carbon', 'Frame, wind and the five lives of a hall', 'Who works here, how it was counted, and the number to doubt', 'What is in the IFC file and how it was checked', 'Every sheet', 'What changed since the 2021 thesis', 'Files and how to rebuild', 'The low building for 11,000 people, what it costs each home, and grants', 'A year-long trial with a budget, a planting calendar and the numbers that mean go or stop'))])}
[Business plan](docs/business-plan.md) · [Pro forma](docs/espalier-pro-forma.xlsx) · [Drawing set, PDF](docs/drawings/espalier-plan-set.pdf) · [IFC model](docs/ifc/espalier-tower.ifc)

## Rebuild

See [Code and rebuilding](docs/guide/12-code.md).

## License

MIT. Use it, change it, build on it. Third-party licenses are in `docs/vendor/`. Not engineering, legal or investment advice.
"""
CAP = f"""# What is built, what is a draft, and what is missing

Espalier is a concept. "Checked" means a script passes. It does not mean the design is safe to build or worth funding.

## Built and checked

{table(['Item', 'What exists', 'What is checked'], [('IFC model', f"{n0(B['elements'])} parts on {B['storeys']} levels", 'Schema and Massing rules, no collisions among pipes, plant, racks and frame, growing surface matches the sums'), ('Services', f"{len(B['systems'])} networks", 'Joined to risers, clear of structure and racks'), ('Drawings', f'{len(DR)} sheets', 'Every sheet opens and has content'), ('Pro forma', '17 sheets, live formulas', 'No formula errors; matches the website'), ('Engineering sums', 'Sun, crops, energy, water, wind, columns, mat', 'Against hand cases and published ranges'), ('Website', '3D view, IFC viewer, drawings, guide, plan', 'Every page on a desktop and a phone')])}
## Draft: real numbers, weak footing

- **Prices.** Building cost, racks and most unit prices are estimates. The Inputs sheet marks which have a source.
- **Yield.** {MX['greens_y']:.0f} kg of greens a m² a year is at the low end of the published range, but no farm has shown it at this scale for years on end.\n- **Town farm.** Sums, IFC, drawings and workbook are checked against each other. Prices, crew hours, sales and the frame size are first estimates. Rain and heat are monthly averages.\n- **Test room.** The workbook gives the right answer in nine made-up years. Every price in its budget is an estimate, and no school, shop or fire official has been asked.\n- **Crop library.** Growing days mostly have a source. Most yields, prices, labor hours and market sizes are estimates. Plant shapes show size and timing, not botany.
- **Energy per kg.** Near the low end of published farms. It rests on lamps near the best sold today.
- **Greens price.** The model sells about {PC['greens']['sold']/1e6:.0f} million lb a year at ${M['price']:.2f} on average. No buyer has agreed.
- **Structure.** Hand formulas. No computer model, no earthquake check, no soil borings.
- **Crew size.** Each worker must sell {LQ['ratio']:.1f} times as much as at the best-documented large farm.\n- **Water.** Monthly balance from rules of thumb and average temperatures. Peak-day flow, water quality and utility capacity are not checked.\n- **Well.** No test well, no water sample, and no word from the county or town.\n- **Roof airflow.** Twelve coolers stand close together behind a screen. Nobody has checked that they do not breathe their own warm air.
- **Weather.** Typical monthly sun, not a full-year weather file.
- **Site.** The parcel is made up. Water, gas and power service are guesses.

## Missing

- Fire test of 17-tier racks, and a fire official's view of a 10 m sealed hall in a high-rise
- Evacuation, smoke and crane rescue studies
- Vibration, stack effect and airflow studies
- Reinforcement, connections, facade details and specifications
- Small pipes, wiring, hangers and controls in the model
- Zoning. A 151 m tower would need new zoning in the Town of Hempstead
- Bids, letters from utilities, buyer contracts, appraisal, legal and tax advice
"""
pathlib.Path("CAPABILITIES.md").write_text(CAP); README = README.replace("## Rebuild", "[What is built and what is missing](CAPABILITIES.md) · [Changes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)\n\n## Rebuild")
pathlib.Path("README.md").write_text(README); print("text ok", len(PLAN.split()), "words in plan")
