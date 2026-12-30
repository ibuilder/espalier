# Water and sewer

The building buys about **67,000 gallons of city water a day**, 24.5 million a year. A small well pumps about 32,400 more for the roof coolers.

| Use | Gallons a day | Million gallons a year |
| --- | ---: | ---: |
| Roof coolers | 66,900 | 24.4 |
| Farm, new water | 28,100 | 10.3 |
| Market, kitchens, staff, visitors | 8,100 | 3.0 |
| **Total used** | **103,100** | **37.6** |
| Less well water | 32,400 | 11.8 |
| Less rain caught and used | 4,200 | 1.5 |
| **Bought from the city** | **67,200** | **24.5** |

Reject water from the water-cleaning plant feeds the coolers when they run wet. In cold months some of it goes to the sewer instead, about 700 gallons a day on average.

## Water inside the farm

The plants breathe out 138,100 gallons a day. The cooling coils catch about 90% of it, and it goes back to the trays. So the farm needs only 28,100 gallons of new water a day.

The same crops in a field would take about 539 million gallons a year. This building takes 93% less, well water included.

## Hybrid roof coolers

Every kilowatt-hour of lamp power ends up as heat. The roof gets rid of 125 million kWh of it a year. Plain cooling towers do that by [evaporating water](https://www.energy.gov/node/849241), all year.

The twelve hybrid coolers have a dry coil that works first. Water is sprayed only when the air is too warm. In this model they are all dry below 5 °C and all wet above 22 °C, and shed 53% of the year's heat without water. A US national lab that tried the idea on its data center [halved its water use in the first year](https://www.nrel.gov/docs/fy18osti/70433.pdf). Its climate is drier than Long Island's, so test this with a full weather file.

|  | Plain towers, no well | Hybrid, no well | Hybrid and well |
| --- | ---: | ---: | ---: |
| City water, gallons a day | 175,000 | 100,000 | 67,000 |
| Well water, gallons a day | 0 | 0 | 32,000 |
| Sent to sewer, gallons a day | 44,000 | 30,000 | 30,000 |
| Building cost, all in | $611.0 million | $615.2 million | $615.6 million |
| Operating profit a year | $44.83 million | $44.79 million | $44.85 million |
| Owners' return a year | 2.9% | 2.7% | 2.7% |

**The coolers do not pay for themselves.** They add about $4.2 million with design and contingency, and the water they save is worth about the same as the extra fan power. The reason to buy them is supply: a water district is far more likely to say yes to 67,000 gallons a day than to 175,000.

**The well does pay.** It adds about $0.5 million with design and contingency, and saves about $59,000 a year.

Both have an on and off switch on the Inputs sheet.

## The small well

- **Size.** 45 gallons a minute, the most the state allows on one property [before it asks for a Long Island well permit](https://dec.ny.gov/environmental-protection/water/water-quantity). It is pumped about four hours in five.
- **Use.** Roof coolers only. It never touches crops, kitchens or taps. Its pipes are separate and marked.
- **Season.** It works hardest from April to October. In winter the coolers need almost no water.
- **County rule.** Nassau's ordinance was written [to stop private drinking-water wells where public water is available](https://semspub.epa.gov/work/02/112793.pdf). It does not clearly speak to a cooling well. Ask the county health department and the town water department first.
- **Pollution.** Parts of Nassau's aquifer carry [industrial solvents](https://pubs.usgs.gov/wri/1990/4182/report.pdf). A polluted well would put solvents into the air at the roof, and pumping can move a plume. Test before drilling the real well.
- **Fallback.** If the answer is no, city water takes over. The building then buys 100,000 gallons a day.

## Where the rest comes from

- **City main.** The [Town of Hempstead's Department of Water](https://ecode360.com/15509137) serves East Meadow. Its water comes from wells in [Long Island's aquifer](https://static1.squarespace.com/static/5b72eb5b8ab7222baffc8dbb/t/5d52bd9788d42a0001983acd/1565703580238/What+Does+Your+Water+Cost_+2019+CCE+8_9final+%28002%29.pdf). An 8-inch main enters from the street.
- **Rain.** The roofs and parking canopies catch about 2.2 million gallons a year. A 700 m³ tank in the lower basement holds it.
- **Condensate.** 45.4 million gallons a year off the cooling coils, in its own tank.

## Sewer

About **30,000 gallons a day** leaves for the public sewer through an 8-inch line. The rest evaporates or leaves in the food.

| Source | Gallons a day | What is in it |
| --- | ---: | --- |
| Cooler drain and winter reject water | 14,000 | Minerals, treatment chemicals |
| Spent nutrient water | 7,900 | Nitrogen, phosphorus, potassium salts |
| Restrooms, kitchens, cleaning | 7,700 | Ordinary sewage; kitchens drain through grease traps |

- **Where it goes.** Nassau County's system, most likely the Cedar Creek plant in Wantagh. Confirm this first. The county's two big plants each treat [about 58 million gallons a day](https://www.nassaucountyny.gov/1882/Wastewater-Management-Program) and are allowed 70 and 72, so space at the plant is not the problem. The local pipe might be.
- **Permit.** Cooler drain and nutrient water are not household sewage. Expect a county [industrial waste discharge permit](https://www.nassaucountyny.gov/1874/Permits-Fees), a meter and a sampling point.
- **Never to the ground.** Nitrogen is already a problem in the aquifer people drink from. No septic system, no drain field.

## Storm water

Roofs drain to the rain tank. The tank overflow, paving and plaza drain to rain gardens, then an 18-inch storm line. No storm water goes to the sanitary sewer.

## What it costs

About $0.26 million a year for water and sewer together, at $6 and $10 per 1,000 gallons. Both prices are estimates.

These are averages from published rules of thumb, not a plumbing design. Sheets P-201 and M-202 show the flows and the months.
