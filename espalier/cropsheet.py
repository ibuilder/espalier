"""Three workbook sheets: the crop library, a live crop calculator and the life of each crop in days."""
from . import crops as cr, farm as f
from .program import *
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import PatternFill
N = len(cr.LIB); R0 = 5; R1 = R0+N-1
def inputs(sec, inp, USD, NUM, PCT, D2):
    sec("Crop by crop model")
    inp("cw_kwh", "Own power, per kWh", cr.KWH, '$0.000', "Yearly energy bill on the Operations sheet divided by the power used, without the engines themselves")
    inp("cw_fan", "Fans, pumps and cooling on top of lamps", .30, PCT, "The energy engine works out 26% for a greens hall")
    inp("cw_chg", "Yearly charge for money tied up", cr.CHARGE, PCT, "About what a 20-year loan at 6.75% costs each year, rounded down")
    inp("cw_mush", "Mushroom racks and climate, per m²", 500, USD, "Estimate")
    inp("cw_pop", "People in the New York metro area", cr.METRO, NUM, "Census, rounded")
    inp("cw_share", "Most of the metro's appetite one farm could win", cr.SHARE, PCT, "Judgment. This sets how many halls of each crop could be sold")
    inp("cw_rue", "Light limit, grams of dry plant per mol of light", cr.LIMIT, '0.00', "Near the best held by leafy crops with extra CO2. A yield above this is not believable")
def add(sheet, put, title, head, R, st):
    USD, NUM, PCT, D2, INP, BOLD, GREY = (st[k] for k in ("USD", "NUM", "PCT", "D2", "INP", "BOLD", "GREY")); C = list(cr.C.values())
    # ---- library
    A = sheet("Crop library", [26, 14, 12, 9, 9, 11, 10, 11, 10, 10, 8, 8, 10, 10, 11, 10, 11, 11, 11, 10, 12, 54, 70]); title(A, "What the building could grow", "Typed assumptions for one square metre of tray. Blue figures are estimates unless the last column names a source. A trial hall should replace them.")
    head(A, 4, ["Crop", "Group", "Where", "Sprout, days", "Nursery, days", "First harvest, days in hall", "Picking, days", "Harvest, kg per m² per crop", "Light, mol a day", "Air, °C", "Feed, EC", "pH", "Height, cm", "Dry share", "Sold part of plant", "Net price, $/lb", "Labor, h/kg", "Seed and feed, $/lb grown", "Packing, $/lb", "Sold share", "Eaten, lb a person a year", "Life and risk", "Source"])
    for i, c in enumerate(C):
        r = R0+i
        for col, v, fm in (("A", c["name"], None), ("B", c["group"], None), ("C", dict(hall="Hall", greenhouse="Roof", mushroom="Dark room")[c["place"]], None), ("D", c["germ"], '0'), ("E", c["nursery"], '0'), ("F", c["first"], '0'), ("G", c["window"], '0'), ("H", c["kg"], '0.00'), ("I", c["dli"], '0.0'), ("J", c["temp"], None), ("K", c["ec"], '0.0'), ("L", c["ph"], '0.0'), ("M", c["height"], '0'), ("N", c["dm"], PCT), ("O", c["hi"], '0%'), ("P", c["price"], D2), ("Q", c["labor"], '0.000'), ("R", c["inputs"], D2), ("S", c["pack"], D2), ("T", c["sold"], '0%'), ("U", c["eat"], '0.000')): put(A, f"{col}{r}", v, fm, INP if col >= "D" else st["BASE"], al="right" if col >= "D" else None)
        put(A, f"V{r}", c["stop"]+". "+c["watch"], font=GREY, wrap=True); u = cr.SRC[c["src"]]; put(A, f"W{r}", u[0]+(" "+u[1] if u[1] else ""), font=GREY, wrap=True)
    A.freeze_panes = "B5"
    # ---- model
    W = [26, 11, 9, 13, 10, 10, 12, 14, 12, 11, 14, 13, 13, 13, 13, 14, 14, 14, 12, 13, 13, 14]; Z = sheet("Crop model", W); title(Z, "One hall of each crop for a year", "Type halls in column B to try a planting plan. Everything else follows the Crop library and Inputs sheets. Shared floors, elevators and the plant room are not charged to any crop.")
    head(Z, 4, ["Crop", "Halls to plant", "Tiers", "Growing surface, m²", "Days a crop holds its tray", "Crops a year", "Harvest, kg per m² a year", "Sold per hall, lb a year", "Sold, lb a day", "Power, kWh per lb sold", "Sales", "Labor", "Packing and freight", "Seed and feed", "Power", "Office and sales", "Left per hall", "Cost to build and equip", "After yearly charge for money", "Dry grams per mol of light", "Light check", "Most halls the region could buy"])
    P = lambda col, r: f"'Crop library'!{col}{r}"
    for i, c in enumerate(C):
        r = R0+i; g = c["place"]; put(Z, f"A{r}", f"={P('A', r)}"); put(Z, f"B{r}", cr.PLAN.get(list(cr.C)[i], 0), '0.00;;"-"', INP)
        put(Z, f"C{r}", 1 if g == "greenhouse" else 4 if g == "mushroom" else f"=MIN({TIERS},INT({cr.RACK_H}/MAX(0.5,({P('M', r)}+24)/100)+0.000000001))", '0')
        put(Z, f"D{r}", round(f.GH_CROP, 3) if g == "greenhouse" else f"={RACK_M2:.4f}*C{r}", NUM); put(Z, f"E{r}", f"={P('F', r)}+{P('G', r)}+{cr.CLEAN}", '0'); put(Z, f"F{r}", f"=365/E{r}", '0.0'); put(Z, f"G{r}", f"=F{r}*{P('H', r)}", '0.0'); put(Z, f"H{r}", f"=G{r}*D{r}*2.20462*{P('T', r)}", NUM); put(Z, f"I{r}", f"=H{r}/365", NUM)
        lamp = f"{f.lamp_kwh('tomato'):.4f}" if g == "greenhouse" else f"{P('I', r)}*365/0.9/3/3.6"; kwh = f"(D{r}*{lamp}*(1+{R('cw_fan')})"+(f"+G{r}*D{r}*2.5)" if g == "mushroom" else ")")
        put(Z, f"J{r}", f"={kwh}/H{r}", '0.0'); put(Z, f"K{r}", f"=H{r}*{P('P', r)}", USD); put(Z, f"L{r}", f"=G{r}*D{r}*{P('Q', r)}*{R('wage')}", USD); put(Z, f"M{r}", f"=H{r}*({P('S', r)}+{R('freight')})", USD); put(Z, f"N{r}", f"=G{r}*D{r}*2.20462*{P('R', r)}", USD); put(Z, f"O{r}", f"=J{r}*H{r}*{R('cw_kwh')}", USD); put(Z, f"P{r}", f"=K{r}*{R('sga')}", USD); put(Z, f"Q{r}", f"=K{r}-SUM(L{r}:P{r})", USD, BOLD)
        shell = f"{R('c_gh')}*{GH_M2/2*SF:.1f}" if g == "greenhouse" else f"{R('c_farm5' if g == 'mushroom' else 'c_greens')}*{cr.HALL_M2*SF:.1f}"; gear = f"{R('eqgh')}*D{r}" if g == "greenhouse" else f"{R('cw_mush')}*D{r}" if g == "mushroom" else f"{R('eq')}*D{r}*(0.6+0.4*{P('I', r)}/13.25)"
        put(Z, f"R{r}", f"=({shell}*{R('shellx')}+{gear})*(1+{R('soft')})*(1+{R('cont')})", USD); put(Z, f"S{r}", f"=Q{r}-R{r}*{R('cw_chg')}", USD, BOLD)
        if g == "mushroom" or c["group"] == "Microgreens": put(Z, f"T{r}", "n/a", al="right"); put(Z, f"U{r}", "Fed by seed" if g == "hall" else "Fed by block", al="right", font=GREY)
        else: put(Z, f"T{r}", f"=G{r}*1000*{P('N', r)}/{P('O', r)}/({P('I', r)}*365)", '0.00'); put(Z, f"U{r}", f'=IF(T{r}<={R("cw_rue")},"OK","Too high")', al="right")
        put(Z, f"V{r}", f"={P('U', r)}*{R('cw_pop')}*{R('cw_share')}/H{r}", '#,##0.00')
    q = R1+2; head(Z, q, ["Your planting plan", "Total"]+[""]*20); rows = []; S_ = lambda c, w="": f"=SUMPRODUCT($B${R0}:$B${R1},{c}{R0}:{c}{R1})"
    hall = '+'.join([f'SUMIF(\'Crop library\'!C{R0}:C{R1},"Hall",B{R0}:B{R1})']); gm = f"('Crop library'!$B${R0}:$B${R1}=\"Greens\")*$B${R0}:$B${R1}"
    T = [("Growing halls used, of 9", "="+hall, '0.00'), ("Sold, lb a year", S_("H"), NUM), ("Sales", S_("K"), USD), ("Left after growing costs", S_("Q"), USD), ("After yearly charge for money", S_("S"), USD), ("Greens, average harvest, kg per m² a year", f"=SUMPRODUCT({gm},G{R0}:G{R1})/SUMPRODUCT({gm})", '0.0'), ("Greens, average harvest used in the pro forma", f"={f.CROPS['greens']['y']}*{R('yield')}*{R('yieldg')}", '0.0'), ("Greens, average net price per lb", f"=SUMPRODUCT({gm},K{R0}:K{R1})/SUMPRODUCT({gm},H{R0}:H{R1})", D2), ("Greens, average net price in the pro forma", f"={R('p_greens')}", D2), ("Crops planted beyond what the region could buy", f"=SUMPRODUCT(--(B{R0}:B{R1}>V{R0}:V{R1}))", '0')]
    for i, (n, fx, fm) in enumerate(T): put(Z, f"A{q+1+i}", n); put(Z, f"B{q+1+i}", fx, fm, BOLD)
    Z.column_dimensions["A"].width = 46; Z.column_dimensions["B"].width = 15; Z.freeze_panes = "C5"; RED = PatternFill("solid", bgColor="F6D5CC"); GRN = PatternFill("solid", bgColor="D5EBCB")
    Z.conditional_formatting.add(f"S{R0}:S{R1}", CellIsRule(operator="lessThan", formula=["0"], fill=RED)); Z.conditional_formatting.add(f"S{R0}:S{R1}", CellIsRule(operator="greaterThanOrEqual", formula=["0"], fill=GRN)); Z.conditional_formatting.add(f"B{R0}:B{R1}", FormulaRule(formula=[f"B{R0}>V{R0}"], fill=RED))
    # ---- calendar
    K = sheet("Crop life", [26, 10, 10, 11, 10, 10, 12, 14, 14]+[2.6]*52); title(K, "Seed to harvest, week by week", "Each square is a week from sowing. Follows the Crop library, so changing a day count moves the bars.")
    head(K, 4, ["Crop", "Sprout ends, day", "Nursery ends, day", "First harvest, day", "Last harvest, day", "Trays changed a day per hall, %", "Trays changed a day per hall", "Lb per day per hall", ""]+list(range(1, 53))); K.row_dimensions[4].height = 58
    for i, c in enumerate(C):
        r = R0+i; put(K, f"A{r}", f"={P('A', r)}"); put(K, f"B{r}", f"={P('D', r)}", '0'); put(K, f"C{r}", f"=B{r}+{P('E', r)}", '0'); put(K, f"D{r}", f"=C{r}+{P('F', r)}", '0'); put(K, f"E{r}", f"=D{r}+{P('G', r)}", '0'); put(K, f"F{r}", f"=1/'Crop model'!E{r}", PCT); put(K, f"G{r}", f"='Crop model'!D{r}/{cr.TRAY_M2}/'Crop model'!E{r}", NUM); put(K, f"H{r}", f"='Crop model'!I{r}", NUM)
    rng = f"J{R0}:{L(61)}{R1}"; wk = "J$4*7-3.5"
    for cond, col in ((f"{wk}<=$B{R0}", "C9B79A"), (f"{wk}<=$C{R0}", "BFE3A2"), (f"{wk}<=$D{R0}", "4F9A4A"), (f"{wk}<=$E{R0}", "E0457B")): K.conditional_formatting.add(rng, FormulaRule(formula=[cond], fill=PatternFill("solid", bgColor=col), stopIfTrue=True))
    n = R1+2
    for i, (t, col) in enumerate((("Sprout", "C9B79A"), ("Nursery, or threads filling a block", "BFE3A2"), ("Growing in the hall", "4F9A4A"), ("Picking", "E0457B"))): put(K, f"A{n+i}", t); K[f"B{n+i}"].fill = PatternFill("solid", fgColor=col)
    K.freeze_panes = "B5"
