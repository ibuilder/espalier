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
    w = f.water(); into = w["city"]+w["rain_used"]+w["well"]; out = w["evap"]+w["sewer"]+.05*w["domestic"]+w["makeup"]; assert abs(into-out)/into < .001        # makeup leaves in the crop and as vapor the coils miss
    e = f.energy(); assert w["reject"] > e["cooling"] and .3 < w["evap"]/w["reject"] < 1.5; assert f.water(own=False)["tower"] < w["tower"]
    P = f.water(hybrid=False, well=False); assert .40 < 1-w["tower"]/P["tower"] < .70 and w["city"] < P["city"]/2; assert max(m[1] for m in w["months"])*1e6/31/1440/f.GAL < 45
def test_structure(): a = st.outrigger(); assert a["ratio2"] > 400 and st.slab()["ok"] and st.rack_load()[1] < 12 and st.reuse_load(2) < 12
def test_workbook():
    m = F["money"]; assert abs(m["yoc"]-m["noi"]/m["t26"]) < 1e-9 and m["noi"] > 0 and m["wyoc"] > m["yoc"]
    assert abs(m["sold"]-sum(F["harvest"][k]*f.CROPS[k]["sold"]*f.LB for k in F["harvest"]))/m["sold"] < .001
def test_cases(): c = {n: d["yoc"] for n, d, _ in F["cases"]}; assert c["Base plan"] == F["money"]["yoc"] and min(c.values()) == c["Staffed at AeroFarms' Virginia rate"]
def test_people():
    from espalier import people as p
    J = p.jobs(); P = p.produce(); m = F["money"]; assert abs(J["own"]-m["jobs_own"]) < 1 and abs(J["total"]-m["jobs_all"]) < 2; assert abs(P["total"]["sold"]-m["sold"])/m["sold"] < .001; assert abs(sum(v for *_, v in P["plan"])-P["crops"]["greens"]["sold"]) < 1 and abs(sum(p.CHANNEL.values())-1) < 1e-9; assert J["office_pay"] < .09*m["sales"]
def test_crops():
    """Every crop obeys the light limit, the workbook agrees with the engine, and the drawing of each plant matches its height."""
    from espalier import crops as c, plants as pl
    X = F["crops"]; assert len(c.C) == len(X["model"]) >= 35 and sum(c.PLAN.values()) == 9
    for k, v in c.C.items():
        m = c.model(v); assert m["light_ok"], k; assert abs(m["after"]-X["model"][k]["after"]) < 1, k; assert sum(d for _, d in c.stages(v)) == v["germ"]+v["nursery"]+c.cycle(v); M = pl.mesh(k, m["days"]+v["window"]); top = max(p[2] for P, _ in M.values() for p in P); H = v["height"]/100+(.15 if v["group"] == "Mushrooms" else 0); assert .5 < top/H < 1.5, (k, top, H)
    assert all(u <= c.model(c.C[k])["market"]+1e-9 for k, u in c.PLAN.items())                # nothing planted past its market
    b = c.mix(c.best()); a = c.mix(c.PLAN); assert b["after"] > a["after"] and a["nursery"] < c.NURSERY and b["nursery"] < c.NURSERY
    e = f.energy(); assert abs((F["money"]["energy"]-F["money"]["waterc"])/(e["total"]*1e6)/c.KWH-1) < .02 and abs(a["gwh"]/(e["lamp"]["greens"]+e["lamp"]["herbs"])/1.3-1) < .1
def test_crop_workbook():
    from openpyxl import load_workbook
    from espalier import crops as c, cropsheet as s
    w = load_workbook("docs/espalier-pro-forma.xlsx"); z = w["Crop model"]; assert z.max_row > s.R1+8; assert [w["Crop library"][f"A{s.R0+i}"].value for i in range(s.N)] == [v["name"] for v in c.C.values()]
    assert all(str(z[f"{q}{r}"].value).startswith("=") for r in range(s.R0, s.R1+1) for q in "EFGHJKQS")
def test_base_plan_is_the_crop_list():
    """The tower's greens and herbs figures must equal the planting plan added up crop by crop."""
    from espalier import crops as c
    for g, k, price in (("Greens", "greens", F["money"]["price"]), ("Herbs", "herbs", None)):
        R = [(u, c.C[q], c.model(c.C[q])) for q, u in c.PLAN.items() if c.C[q]["group"] == g]; n = sum(u for u, *_ in R); S = f.surface(k)*n; kg = sum(u*m["kg"] for u, _, m in R); b = f.CROPS[k]
        assert abs(kg/S/b["y"]-1) < .01, k; assert abs(sum(u*m["area"]*v["dli"] for u, v, m in R)/S/(b["ppfd"]*b["h"]*.0036)-1) < .01, k; assert abs(sum(u*m["kg"]*v["labor"] for u, v, m in R)/kg/b["lab"]-1) < .01, k
        if price: assert abs(sum(u*m["rev"] for u, _, m in R)/sum(u*m["sold"] for u, _, m in R)/price-1) < .01
def test_town():
    """The low building has room for what 11,000 people eat, its books agree with its sums, and its heat and water add up."""
    from espalier import town as t
    T = json.load(open("docs/town-figures.json")); S = t.surfaces(); m = T["money"]; e = t.energy(); w = t.water()
    assert S["greens"]+S["herbs"] <= t.RACK_M2 and S["tomato"]+S["pepcuc"] <= t.GH_CROP+1 and S["mushrooms"] <= t.MUSH_M2 and t.frame()["ratio"] < 1
    assert abs(m["sold"]-sum(v["lb"] for v in t.NEED.values())*t.POP)/m["sold"] < .001 and abs(m["jobs"]-t.crew()["jobs"]) < .1 and abs(m["grid"]-e["grid"]) < .001
    assert abs(m["sales"]-m["out"]-m["noi"]) < 1 and abs(m["gap"]-(m["bond"]-m["net"])) < 1 and abs(m["home"]-m["gap"]/t.HOMES) < .01
    assert abs(e["heat_free"]+e["heat_gas"]-e["heat_need"]) < 1e-6 and w["rain"] <= w["fallen"] and abs(w["rain"]+w["city_crops"]-w["crops"]) < 1
def test_test_room():
    """The go-or-stop sheet gives the town farm's own result at plan, and the right word for years that go better or worse."""
    import testroom as r
    T = json.load(open("docs/town-figures.json"))["money"]; R = json.load(open("docs/test-room.json")); by = {n: (a, v, h) for n, a, v, h in R["tries"]}
    assert abs(by["Everything at plan"][1]-T["net"]) < 2000 and abs(by["Everything at plan"][2]-T["home"]) < 1; assert {n: w for n, _, _, w in r.TRY} == {n: x[0] for n, x in by.items()}
    assert R["money"]["answer"] == "Start the log" and abs(R["yplan"]/R["money"]["y"]-1) < .01 and R["lines"]["y"] < R["yplan"] and R["lines"]["h"] > .075
    from openpyxl import load_workbook
    w = load_workbook("docs/espalier-test-room.xlsx"); assert w.sheetnames == ["Decision", "Inputs", "Shelves", "Calendar", "Weekly log", "Budget"] and str(w["Decision"]["C27"].value).startswith("=")
