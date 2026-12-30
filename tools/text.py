"""Writes the business plan, the guide and the readme from docs/figures.json, so no number is typed twice."""
import json, pathlib, sys; sys.path.insert(0, ".")
from espalier import farm as f, program as p, sun
from espalier.sources import FUNDING, THESIS
F = json.load(open("docs/figures.json")); M = F["money"]; E = F["energy"]; W = F["water"]; T = F["town"]; C = F["calories"]; CASE = {n: d for n, d, _ in F["cases"]}; B = json.load(open("docs/build.json")); K = json.load(open("docs/checks.json")); DR = json.load(open("docs/drawings/index.json")); G = pathlib.Path("docs/guide"); G.mkdir(exist_ok=True)
m = lambda v: f"${v/1e6:,.0f} million"; m1 = lambda v: f"${v/1e6:,.1f} million"; n0 = lambda v: f"{v:,.0f}"; pc = lambda v: "none" if isinstance(v, str) else f"{v*100:.1f}%"; ge = round(F["feeds"]["Lettuce and other greens"], -4); sf = sum(v for k, v in F["areas"].items() if k != "greenhouse")*p.SF
def table(h, rows, right=()): return "| "+" | ".join(h)+" |\n| "+" | ".join("---:" if i in right else "---" for i in range(len(h)))+" |\n"+"\n".join("| "+" | ".join(map(str, r))+" |" for r in rows)+"\n"
SRC = dict(usda="https://ers.usda.gov/publications/113622", cbpp="https://www.cbpp.org/blog/food-insecurity-remained-high-in-2024-administration-ends-data-collection-before-snap-cuts", nassau="https://lilifepolitics.com/?p=22761", li="https://patch.com/new-york/hauppauge/food-demand-li-cares-pantries-has-increased-30-2023-org", town="https://nlc.org/wp-content/uploads/2024/10/NLC100-Brief-1-Final-1.pdf", census="https://www.census.gov/library/stories/2020/05/america-a-nation-of-small-towns.html", veg="https://ers.usda.gov/data-products/charts-of-note/112836", lettuce="https://www.expanamarkets.com/insights/article/us-fresh-vegetable-consumption-declines-in-2024/", state="https://datarootlabs.com/blog/state-of-vertical-farming-2027", acres="https://verticalfarming.blog/80-acres-farms-shuts-down/", review="https://link.springer.com/article/10.1007/s13593-025-01055-w", energy="https://arpi.unipi.it/handle/11568/1297547", price="https://agfundernews.com/behind-the-greens-why-hydroponic-lettuce-is-not-competitive-yet", share="https://producebusiness.com/the-state-of-controlled-environmental-agriculture/", chp="https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/CHP_Reciprocating_Engines.pdf", psc="https://greencalculus.com/data/pseg-long-island-electricity-rates/", gas="https://commercialenergyadvisors.com/states/new-york/", rlb="https://www.irecruit.co/guides/high-rise-construction-cost", fmi="https://www.fmi.org/our-research/supermarket-facts", led="https://www.nature.com/articles/s41438-020-0283-7", glass="https://core.ac.uk/works/17488033", diffuse="https://edepot.wur.nl/692982", credits="https://www.grantthornton.com/insights/alerts/tax/2025/insights/energy-incentives-under-obbba-what-you-need-to-know", solar="https://www.seia.org/initiatives/finance-tax", mush="https://extension.psu.edu/specialty-mushrooms-on-the-rise-insights-from-the-2025-usda-report", numc="https://en.wikipedia.com/wiki/List_of_tallest_buildings_on_Long_Island", imports="https://ers.usda.gov/sites/default/files/_laserfiche/outlooks/114097/VGS-378.pdf?v=77857")
SRC.update(dec="https://dec.ny.gov/environmental-protection/water/water-quantity", townwater="https://ecode360.com/15509137", nassewer="https://www.nassaucountyny.gov/1882/Wastewater-Management-Program", sewfee="https://www.nassaucountyny.gov/1874/Permits-Fees", tower="https://www.energy.gov/node/849241", sole="https://static1.squarespace.com/static/5b72eb5b8ab7222baffc8dbb/t/5d52bd9788d42a0001983acd/1565703580238/What+Does+Your+Water+Cost_+2019+CCE+8_9final+%28002%29.pdf", geo="https://dec.ny.gov/environmental-protection/water/water-quantity/water-well-contractor-program")
K3 = lambda v: f"{round(v, -3):,.0f}"; mg = lambda ml: f"{ml/3.785:.1f}"; DAY = lambda ml: f"{round(ml*1e6/365/3.785, -2):,.0f}"
L = lambda k, t: f"[{t}]({SRC[k]})"
hungry = M["foodlb"]/28.6
PLAN = f"""# Espalier business plan

A 151 m farm tower with a supermarket and marketplace at its feet. Concept, December 30, 2026.

## The short version

- **What it is.** Nine growing halls stacked in a tower, a greenhouse on the market roof, and a supermarket, marketplace and food hall at street level. It sits on four acres.
- **What it grows.** {M['sold']/1e6:.1f} million lb of food a year, mostly salad greens. That covers the greens of about {n0(ge)} people.
- **What it costs.** {m(M['t26'])} in 2026 dollars, or {m(M['tc'])} to fund by 2032 with price growth and interest.
- **What it earns.** About {m(M['noi'])} a year in operating profit once full, before loan payments. That is {pc(M['yoc'])} of its cost.
- **The catch.** Owners would earn about {pc(M['irr'])} a year in the base plan. That is too little for the risk. With 15% in grants and a 5.25% loan it rises to {pc(CASE['Grants cover 15%, loan at 5.25%']['irr'])}. If everything goes right it reaches {pc(CASE['Best case: 15% grants, 5.25% loan, 99 kg, $800 racks']['irr'])}.
- **The advice.** Start with one test hall in a rented warehouse. Build the tower only after the greens sell at the planned price under contract.

## Why do it

**Hunger is real here.** {L('cbpp', 'About 47.9 million Americans')} lived in homes that had trouble getting enough food in 2024, 13.7% of households. For homes with children it was 18.4%. That was the government's last yearly count. In Nassau County, {L('nassau', 'an estimated 107,760 people')} faced it in 2023, up from 97,520 a year before.

**But hunger is mostly about money, not lettuce.** America grows enough food. People go without because they cannot pay for it. A tower that only sells $4 salad boxes helps nobody who is hungry. So 10% of the greens, about {M['foodlb']/1e6:.1f} million lb a year, go to food banks at cost. That matches the greens of {n0(round(hungry, -3))} people, and it costs the farm {m1(M['foodcost'])} a year in sales it gives up. A food bank depot with its own dock is built into the ground floor.

**Our vegetables travel far.** Imports made up {L('imports', "about a third of the country's vegetables")} in 2025, and more for tomatoes and cucumbers. Growing near shoppers cuts days off the trip. It does not cut the carbon, because lamps use more energy than trucks.

## What it takes to feed an average town

The average American city or town had {L('town', 'about 11,000 people')} in 2020. {L('census', 'Three in four')} have fewer than 5,000.

{table(['Food', 'Lb a person a year', 'Growing surface needed', 'In this tower'], [(k, v['lb'], f"{n0(v['m2'])} m²", f"{v['floors']*100:.0f}% of one {'greenhouse half' if v['crop'] in ('tomato', 'pepcuc') else 'hall or floor'}") for k, v in T.items()], (1, 2))}
**One tall hall grows the greens for six average towns.** A town does not need a skyscraper. It needs a low building with about {n0(round(M['townst'], -2))} m² of racks and {n0(round(M['towngh'], -2))} m² of greenhouse. That costs about {m1(M['town'])}, or ${n0(round(M['townp'], -1))} a person, once.

**Nobody should grow a whole diet under lamps.** Every calorie for one person would take about {C['kwh_day']:.0f} kWh a day, ${C['cost']:.0f} of power at Long Island prices. For the town that is {C['mw']:.0f} megawatts, day and night. Grain, beans, potatoes, onions and most fruit stay in fields. The marketplace buys them from regional farms.

## The building

{table(['Part', 'What is there'], [('Two basements', 'Water tanks, cold store, water treatment, a small fish hall'), ('Ground floor', 'Supermarket, 18-stall marketplace, food bank depot, docks, engine room'), ('Second floor', 'Food hall, teaching kitchen, community hall, packing hall'), ('Podium roof', f"{n0(round(p.GH_M2, -1))} m² greenhouse for tomatoes, peppers and cucumbers"), ('Tower, floors 3 to 4', 'Nursery, mechanical floor'), ('Tower, floors 5 to 23', 'Nine tall growing halls: eight of greens, one of herbs, with a mechanical floor between'), ('Tower, floors 24 to 26', 'Strawberries, mushrooms, leased crop lab'), ('Top', 'Restaurant, lookout, rooftop plant')])}
**It can become something else.** Each 10 m hall can take one new floor and become two lab or school floors, or two new floors and become three levels of homes. The brackets, blocked doorways and floor strength are built in from the start, and the wall panels unhook. Drawing A-601 shows how.

## The market

- Indoor-grown salads are {L('share', 'up to 5% of the national retail market and over 15% in the Northeast')}, by one trade estimate.
- Local greenhouse packs sold for {L('price', '$10 to $16 a lb on the shelf')} in a trade survey. The plan nets $7.80 a lb from grocers, and $7.05 on average across all buyers.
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

{table(['', 'Gallons a day'], [('City water bought', K3(W['gpd'])), ('of what is used, cooling towers', DAY(W['tower'])), ('of what is used, crops', DAY(W['farm'])), ('Sent to sewer', K3(W['sewer_gpd']))], (1,))}
- **Source:** the Town of Hempstead main, plus rain and water caught off the cooling coils. There is no well in the design. A small one could supply part of the cooling water.
- **Sewer:** the county system, with a discharge permit for tower drain and nutrient water.
- **Cost:** about ${M['waterc']/1e6:.2f} million a year, an estimate.
- **Risk:** the water district may not want a customer this large. Hybrid coolers that run dry in cool months could cut the biggest use about in half.

## Money

{table(['', 'Base plan'], [('Cost, 2026 dollars', m(M['t26'])), ('Total to fund, with growth and interest', m(M['tc'])), ('Sales in a full year, 2026 dollars', m(M['sales'])), ('Operating profit in a full year, 2026 dollars', m(M['noi'])), ('Profit over cost', pc(M['yoc'])), ('Return on the whole project, a year', pc(M['pirr'])), ('Return to owners, a year', pc(M['irr'])), ('Profit over loan payment, 2037', f"{M['dscr']:.2f}x")], (1,))}
### What changes the answer

{table(['Case', 'Profit a year', 'Profit over cost', "Owners' return"], [(n, m(d['noi']), pc(d['yoc']), "Loses money" if isinstance(d['irr'], str) or d['irr'] < 0 else pc(d['irr'])) for n, d, _ in F['cases']], (1, 2, 3))}
Three things decide it: the price of greens, the yield, and the cost of racks. The [workbook](espalier-pro-forma.xlsx) is live. Change a blue number and every sheet follows.

### Where the money could come from

{table(['Source', 'Could cover', 'Status'], [r[:3] for r in FUNDING])}
Nothing is funded and nobody has been asked.

## Steps

{table(['When', 'Step', 'Go on only if'], [('2027 to mid-2028', 'Test hall in a rented warehouse', 'Greens sell at $7 a lb or more, at 80 kg a m²'), ('2027 to 2029', 'Contracts, land, rezoning, utility letters', 'Most of the greens are under contract'), ('2028 to 2029', 'Design and full-scale fire test of loaded racks', 'The fire official accepts tall halls'), ('2030', 'Close the loan, dig', 'Costs hold within 10%'), ('2033', 'Market opens, first halls planted', ''), ('2036', 'Full harvest', '')])}
## People

About {n0(round(M['labor']/31/1900, -1))} farm jobs, from tray technicians to growers, at an average of $31 an hour with benefits. Add building, office, market and restaurant staff. Cranes do the lifting, so many jobs suit people who cannot do field work. Hire the head grower, the food safety lead and the sales lead during the test hall.

## Main risks

{table(['Risk', 'What we do about it'], [('Greens price falls 15%', f"Profit drops to {m(CASE['Greens price 15% lower']['noi'])} and owners lose money. Fix prices in contracts before building"), ('Yield comes in low', 'Prove it for a year in the test hall'), ('Fire rules block 17-tier halls', 'Test first. Fallback is 5 m halls, which lose money at high-rise prices'), ('Power, gas, water or sewer cannot serve the site', 'Letters from all four before land'), ('The town says no to a tower', f"The tallest building in the county is {L('numc', '91 m')}, in the same hamlet. This one is 151 m. Look at denser towns too"), ('Plant disease', 'Halls are sealed from each other; water loops are split by mechanical floor')])}
## What has not been done

No architect, engineer, code official, grower, lender or buyer has reviewed this. The parcel is made up. Prices marked as estimates in the workbook are judgment. This is not investment advice.
"""
pathlib.Path("docs/business-plan.md").write_text(PLAN)
PAGES = [("01-overview", "Overview", f"""The name comes from espalier, the old craft of training fruit trees flat against a wall. This tower does the same to a farm.

{table(['', ''], [('Height', '151 m, as tall as 30 storeys'), ('Floor area', f'{n0(sf)} sq ft, plus the roof greenhouse'), ('Growing surface', f"{n0(sum(F['canopy'].values()))} m², {sum(F['canopy'].values())/4047:.0f} acres, on a four-acre site"), ('Food sold', f"{M['sold']/1e6:.1f} million lb a year"), ('Power', f"{E['total']:.0f} million kWh a year"), ('Cost', m(M['t26'])+' in 2026 dollars')])}
## How the design got here

1. **First try: ordinary 5 m floors.** Seven tiers a floor, with tomato floors behind glass near the top. It cost $612 million and earned 3.4% on cost.
2. **Sun study.** Glass walls give a tall hall about a third of the light tomatoes need. The vines moved to the podium roof, where they get nearly all of it in summer.
3. **Tall halls.** Ten-metre rooms with 17 tiers and cranes need half the slabs and far fewer aisles. Growing surface rose by {(sum(F['canopy'].values())/77000-1)*100:.0f}% for about the same money. Profit over cost more than doubled, to {pc(M['yoc'])}.
4. **A way out.** Those tall halls also turned out to be the reusable part. One becomes two lab floors or three floors of homes.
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
- **The price is power.** Published farms use {L('energy', '10 to 18 kWh a kg')}. This design counts on {E['per_kg_greens_grid']:.1f}. That is good, not normal.

## Watering

Trays flood for a few minutes, then drain. If a pump fails, roots stay damp for hours. Thin-film and mist systems grow a little faster but kill the crop quickly when they stop. Tomatoes and berries get drip lines.

Fish stay in a teaching hall on their own water. The thesis fed plants from fish tanks. At this size one sick tank could reach nine halls of food.
"""),
("04-water-and-sewer", "Water and sewer", f"""The building buys about **{K3(W['gpd'])} gallons of city water a day**, {W['mgal']:.0f} million a year. About {W['tower']/(W['tower']+W['farm']+W['domestic'])*100:.0f}% of what it uses goes to the cooling towers, not the plants.

{table(['Use', 'Gallons a day', 'Million gallons a year'], [('Cooling towers', DAY(W['tower']), mg(W['tower'])), ('Farm, new water', DAY(W['farm']), mg(W['farm'])), ('Market, kitchens, staff, visitors', DAY(W['domestic']), mg(W['domestic'])), ('**Total used**', '**'+DAY(W['tower']+W['farm']+W['domestic'])+'**', '**'+mg(W['tower']+W['farm']+W['domestic'])+'**'), ('Less rain caught and used', DAY(W['rain_used']), mg(W['rain_used'])), ('**Bought from the city**', '**'+DAY(W['city'])+'**', '**'+mg(W['city'])+'**')], (1, 2))}
The waste stream from water cleaning, {DAY(W['brine'])} gallons a day, feeds the cooling towers. It is counted once.

## Water inside the farm

The plants breathe out {DAY(W['transpired'])} gallons a day. The cooling coils catch about 90% of it, and it goes back to the trays. That is why the farm needs only {DAY(W['farm'])} gallons of new water a day.

The same crops in a field would take about {W['field']/3.785:.0f} million gallons a year. Even with the cooling towers, this building uses about {(1-W['city']/W['field'])*100:.0f}% less.

## Why the cooling towers drink so much

Every kilowatt-hour of lamp power ends up as heat. The towers get rid of {W['reject']:.0f} million kWh of heat a year by {L('tower', 'evaporating water')}. Evaporation takes {mg(W['evap'])} million gallons. Another {mg(W['blowdown'])} million is drained off so minerals do not build up.

Running chillers on engine heat saves power but costs water. With electric chillers alone, the towers would need about {(1-f.water(own=False)['tower']/W['tower'])*100:.0f}% less.

**The best way to cut this** is hybrid coolers that run dry in cool months. They could roughly halve tower water, for more roof space, more cost and a little more power. They are not in the design or the budget yet.

## Where it comes from

- **City main.** The {L('townwater', "Town of Hempstead's Department of Water")} serves East Meadow. Its water comes from wells in {L('sole', "Long Island's aquifer")}. An 8-inch main enters from the street.
- **Rain.** The roofs and parking canopies catch about {mg(W['rain'])} million gallons a year. A 700 m³ tank in the lower basement holds it.
- **Condensate.** {mg(W['condensate'])} million gallons a year off the cooling coils, in its own tank.

## Is there a well?

**No. The design has no well.** Three ways to add one:

{table(['Well', 'What it would do', 'What it takes'], [('Small, 45 gallons a minute or less', f"Up to 64,800 gallons a day, about {64800/(W['tower']*1e6/365/3.785)*100:.0f}% of cooling-tower water", 'Below the size that needs a state Long Island well permit. Driller reports and local approval still apply'), ('Large supply well', f"All tower water, {W['tower_gpm']:.0f} gallons a minute on average and roughly twice that on hot days", 'A state permit, pumping tests and a case for taking aquifer water'), ('Open-loop cooling wells', 'Send heat into the aquifer and return the same water. Nearly no water used up', f"About {W['reject']*1e6/8760/11.63*4.403/1000:.1f} thousand gallons a minute at a 10 °C rise. Many wells, a state permit, and likely too much for four acres")])}
The state regulates Long Island wells {L('dec', 'over 45 gallons a minute')} on one property. The rule {L('geo', 'covers open-loop cooling wells')} too. The first one is worth asking about. Water for crops would still be cleaned and tested.

## Sewer

About **{K3(W['sewer_gpd'])} gallons a day** leaves for the public sewer through an 8-inch line. The rest evaporates or leaves in the food.

{table(['Source', 'Gallons a day', 'What is in it'], [('Cooling-tower drain', DAY(W['blowdown']), 'Minerals, treatment chemicals'), ('Restrooms, kitchens, cleaning', DAY(W['domestic']*.95), 'Ordinary sewage; kitchens drain through grease traps'), ('Spent nutrient water', DAY(W['bleed']), 'Nitrogen, phosphorus, potassium salts')], (1,))}
- **Where it goes.** Nassau County's system, most likely the Cedar Creek plant in Wantagh. Confirm this first. The county's two big plants each treat {L('nassewer', 'about 58 million gallons a day')} and are allowed 70 and 72, so space at the plant is not the problem. The local pipe might be.
- **Permit.** Tower drain and nutrient water are not household sewage. Expect a county {L('sewfee', 'industrial waste discharge permit')}, a meter and a sampling point.
- **Never to the ground.** Nitrogen is already a problem in the aquifer people drink from. No septic system, no drain field.
- **Better:** strip and reuse the nutrients first. Priced later.

## Storm water

Roofs drain to the rain tank. The tank overflow, paving and plaza drain to rain gardens, then an 18-inch storm line. No storm water goes to the sanitary sewer.

## What it costs

About ${M['waterc']/1e6:.2f} million a year for water and sewer together, at $6 and $10 per 1,000 gallons. Both prices are estimates.

These are yearly averages from published rules of thumb, not a plumbing design. A summer day could need half again as much.
"""),
("05-energy", "Energy", f"""{table(['Use', 'Million kWh a year'], [('Crop lamps', f"{E['lamps']:.1f}"), ('Nursery', f"{E['nursery']:.1f}"), ('Fans and pumps', f"{E['fans']:.1f}"), ('Chillers', f"{E['chillers']:.1f}"), ('Market and building', f"{E['building']:.1f}"), ('Cold rooms', f"{E['cold']:.1f}"), ('**Total**', f"**{E['total']:.1f}**")], (1,))}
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
("06-structure-and-reuse", "Structure and reuse", f"""Concrete frame. Two cores at the ends hold the stairs, lifts and pipes and resist the wind, so the 42 by 28 m hall between them has only six columns.

{table(['', ''], [('Slab', '350 mm, post-tensioned, with drop panels'), ('Floor strength', '12 kPa, 250 lb a sq ft'), ('Full racks', '5.1 kPa on average'), ('Sway at the top in design wind', f"{F['structure']['drift2']:.0f} mm, first-pass estimate"), ('Mat foundation', f"66 by 38 m, 2.8 m thick, {n0(F['foundation']['concrete'])} m³")])}
## Reuse

{table(['Turn a hall into', 'Added floors', 'Load against 12 kPa'], [('Labs, workshops, school', 'One, at 5 m', '8.8'), ('Homes', 'Two, at 3.3 m', 'About 12, right at the limit'), ('Data or cold storage', 'None', 'Check the equipment')])}
Brackets for the first new floor are cast into the outer columns. Doorways at the 5 m level are formed in both cores and blocked up. Wall panels are 3 m cassettes on hooks; glass ones fit the same hooks. Homes also need a light court cut through the slabs, so the cables in the concrete must leave room for it now.

These are hand formulas. A structural engineer must redo them.
"""),
("07-models", "IFC model", f"""One IFC4 file, [espalier-tower.ifc](../ifc/espalier-tower.ifc), {n0(B['elements'])} parts on {B['storeys']} levels. It opens in Revit, Archicad, Solibri, BlenderBIM or the [viewer on this site](../models.html).

- **Coordinates:** metres. x runs east, y north, z up from the street. The tower's southwest corner is 0, 0.
- **Data:** each part has a `Massing_Espalier` property set with its group, plus loads, areas, watts or ratings. Walls, slabs, columns and doors also carry the standard IFC sets.
- **Systems:** {len(B['systems'])} networks, such as chilled water, nutrient water, sprinklers, lamp power, and data and PoE.
- **Small file:** equal parts share one shape, so 30 storeys fit in 6 MB.

## Checks

- The file passes IFC schema validation and Massing's rule check.
- {n0(K['tested'])} close pairs of services, racks and structure tested: {K['clashes']} collisions. Pipes through walls and slabs are counted as sleeves.
- Growing surface in the model matches the sums within 1%.

The collision check covers what is modeled. Small pipes, wiring, hangers and controls are not.
"""),
("08-drawings", "Drawings", f"{len(DR)} sheets at 11 x 17. [Download the set](../drawings/espalier-plan-set.pdf). Plans, elevations and sections are cut from the IFC file.\n\n"+table(["Sheet", "Title"], [(f"[{a}](../drawings/{a}.pdf)", b) for a, b in DR])),
("09-thesis", "From thesis to tower", f"""This project starts from Matthew Emma's 2021 Georgetown thesis, *The Conversion of Retail Using the Vertical Farm Method of Indoor Agriculture*. Its last pages look ahead to "a thirty story (or more) size vertical farm". This is that building, with the numbers done again.

{table(['Item', 'Thesis', 'Espalier', 'Why'], THESIS)}
What held up: the site logic, the market downstairs, rain capture, grey water, and the idea that a farm can be a kind of real estate. What did not: the energy sums, the operating costs, and the tenants.
"""),
("10-code", "Code and rebuilding", """| Path | What it holds |
| --- | --- |
| `espalier/program.py` | Site, floors, rooms, rack layout. Change this first |
| `espalier/sun.py` | Sun on every face, by month |
| `espalier/farm.py` | Crops, energy, water, glass, the town |
| `espalier/structure.py` | Wind, columns, slab, foundation |
| `espalier/model.py`, `geo.py` | The IFC model |
| `proforma.py` | The workbook, and every what-if run |
| `draw.py` | The drawing set |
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
python tools/text.py && python tools/site.py
python -m pytest tests
```

## Try your own town

- Change `SITE` in `program.py` and the sunshine list in `sun.py`.
- Change gas, power and wage prices on the Inputs sheet.
- Drop halls from the `TOWER` list to make it shorter.
""")]
pathlib.Path("docs/guide/README.md").write_text("# Guide\n\n"+"\n".join(f"{i+1}. [{t}]({s}.md)" for i, (s, t, _) in enumerate(PAGES))+"\n")
for s, t, b in PAGES: (G/f"{s}.md").write_text(f"# {t}\n\n{b}")
README = f"""# Espalier

[![check](https://github.com/ibuilder/espalier/actions/workflows/check.yml/badge.svg)](https://github.com/ibuilder/espalier/actions/workflows/check.yml)

A concept for a 151 m farm tower with a supermarket and marketplace at its feet, built to become something else if the farm ever fails. It comes with a full IFC model, {len(DR)} drawings, a live pro forma, a business plan and tested engineering sums, all generated from code through [Massing](https://github.com/ibuilder/massing). Free for anyone to use.

**[See it live](https://ibuilder.github.io/espalier/)**: 3D tower with a sun control, [business plan](https://ibuilder.github.io/espalier/plan.html), [guide](https://ibuilder.github.io/espalier/guide.html), [IFC viewer](https://ibuilder.github.io/espalier/models.html), [drawings](https://ibuilder.github.io/espalier/drawings.html)

![The tower](docs/cover.jpg)

**Not for construction.** No engineer, architect, grower or lender has reviewed it. The parcel is made up.

## At a glance

{table(['', ''], [('Height', '151 m, as tall as 30 storeys'), ('Growing surface', f"{sum(F['canopy'].values())/4047:.0f} acres stacked on a four-acre site"), ('Food', f"{M['sold']/1e6:.1f} million lb a year, including greens for about {n0(ge)} people"), ('Power', f"{E['total']:.0f} million kWh a year, {E['chp']/E['total']*100:.0f}% from its own gas engines, {E['pv']/E['total']*100:.0f}% from solar"), ('Water', f"{K3(W['gpd'])} gallons a day from the city, {K3(W['sewer_gpd'])} to the sewer"), ('Cost', m(M['t26'])+' in 2026 dollars'), ('Operating profit', m(M['noi'])+' in a full year, before loan payments'), ('Return to owners', f"{pc(M['irr'])} a year in the base plan, {pc(CASE['Grants cover 15%, loan at 5.25%']['irr'])} with grants and cheap loans")])}
## What we found

- **It runs at a profit, but it is a poor investment without help.** The same racks in a tall warehouse cost about half as much.
- **An average American town does not need a tower.** One low building for about {m(M['town'])} would grow the salad crops for 11,000 people.
- **Lamps cannot feed people calories.** A full diet grown indoors would take about {C['kwh_day']:.0f} kWh a person a day.
- **Sun belongs on the roof.** Glass walls bring a stacked hall about a third of the light tomatoes need.
- **An on-site plant pays here.** The farm needs power and cooling around the clock, and engines give both.
- **Hunger is about money.** A tenth of the greens goes to food banks at cost, and the model shows what that costs.

## Guide

{table(['Page', ''], [(f"[{t}](docs/guide/{s}.md)", d) for (s, t, _), d in zip(PAGES, ('Size, numbers and how the design changed', 'Where the sun lands and which glass to use', 'Crops, yields and hydroponics', 'How much, from where, wells, and what goes to the sewer', 'Cogeneration, solar, PoE and carbon', 'Frame, wind and the five lives of a hall', 'What is in the IFC file and how it was checked', 'Every sheet', 'What changed since the 2021 thesis', 'Files and how to rebuild'))])}
[Business plan](docs/business-plan.md) · [Pro forma](docs/espalier-pro-forma.xlsx) · [Drawing set, PDF](docs/drawings/espalier-plan-set.pdf) · [IFC model](docs/ifc/espalier-tower.ifc)

## Rebuild

See [Code and rebuilding](docs/guide/10-code.md).

## License

MIT. Use it, change it, build on it. Third-party licenses are in `docs/vendor/`. Not engineering, legal or investment advice.
"""
CAP = f"""# What is built, what is a draft, and what is missing

Espalier is a concept. "Checked" means a script passes. It does not mean the design is safe to build or worth funding.

## Built and checked

{table(['Item', 'What exists', 'What is checked'], [('IFC model', f"{n0(B['elements'])} parts on {B['storeys']} levels", 'Schema and Massing rules, no collisions among modeled parts, growing surface matches the sums'), ('Services', f"{len(B['systems'])} networks", 'Joined to risers, clear of structure and racks'), ('Drawings', f'{len(DR)} sheets', 'Every sheet opens and has content'), ('Pro forma', '12 sheets, live formulas', 'No formula errors; matches the website'), ('Engineering sums', 'Sun, crops, energy, water, wind, columns, mat', 'Against hand cases and published ranges'), ('Website', '3D view, IFC viewer, drawings, guide, plan', 'Every page on a desktop and a phone')])}
## Draft: real numbers, weak footing

- **Prices.** Building cost, racks and most unit prices are estimates. The Inputs sheet marks which have a source.
- **Yield.** 82 kg a m² a year is inside the published range, but no farm has shown it at this scale for years on end.
- **Energy per kg.** Better than most published farms. It rests on lamps near the best sold today.
- **Greens price.** The model sells about 15 million lb a year at $7.05 on average. No buyer has agreed.
- **Structure.** Hand formulas. No computer model, no earthquake check, no soil borings.
- **Water.** Yearly balance from rules of thumb. Peak-day flow, water quality and utility capacity are not checked. Hybrid coolers and a well are options, not in the design.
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
