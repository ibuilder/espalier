"""Sanity checks on the sums, each against a figure from outside the code or a second way of working it out."""
import sys; sys.path.insert(0, ".")
import json, math
from espalier import farm as f, sun, structure as st, program as p
F = json.load(open("docs/figures.json"))
def test_sun_noon():                                                       # solar altitude at noon = 90 - latitude + declination
    for n, d in ((172, 23.45), (355, -23.45)): assert abs(sun.pos(p.SITE["lat"], sun.decl(n), 0)[0]-(90-p.SITE["lat"]+d)) < .1
def test_sun_flat(): assert abs(sun.year(0, 0)-sum(g*d for g, d in zip(sun.GHI, sun.DAYS))) < 20
def test_lettuce_energy(): assert 7 <= f.energy()["per_kg_greens_grid"] <= 18  # best published test farm 7.2, normal range 10 to 18
def test_yield(): assert 60 <= f.CROPS["greens"]["y"] <= 105
def test_light_use():                                                      # grams of fresh lettuce per mol of light on the crop
    c = f.CROPS["greens"]; g = c["y"]*1000/(c["ppfd"]*c["h"]*3600*365/1e6); assert 8 < g < 25
def test_energy_balance(): e = f.energy(); assert abs(e["pv"]+e["chp"]+e["grid"]-e["total"]) < 1e-6 and e["chp"]*1e6/8760/9000 < .9 and e["absorption"] < e["heat"]
def test_water(): w = f.water(); assert w["condensate"] < w["transpired"] and w["makeup"] < w["transpired"]
def test_water_balance():
    w = f.water(); into = w["city"]+w["rain_used"]; out = w["evap"]+w["sewer"]+.05*w["domestic"]+w["makeup"]; assert abs(into-out)/into < .001        # makeup leaves in the crop and as vapor the coils miss
    e = f.energy(); assert w["reject"] > e["cooling"] and 1.0 < w["evap"]/w["reject"] < 1.5; assert w["tower"] > w["farm"]; assert f.water(own=False)["tower"] < w["tower"]
def test_structure(): a = st.outrigger(); assert a["ratio2"] > 400 and st.slab()["ok"] and st.rack_load()[1] < 12 and st.reuse_load(2) < 12
def test_workbook():
    m = F["money"]; assert abs(m["yoc"]-m["noi"]/m["t26"]) < 1e-9 and m["noi"] > 0 and m["wyoc"] > m["yoc"]
    assert abs(m["sold"]-sum(F["harvest"][k]*f.CROPS[k]["sold"]*f.LB for k in F["harvest"]))/m["sold"] < .001
def test_cases(): c = {n: d["yoc"] for n, d, _ in F["cases"]}; assert c["Base plan"] == F["money"]["yoc"] and min(c.values()) == c["Bad case: price down 15%, yield down 20%, building up 20%"]
