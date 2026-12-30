"""First-pass structural sizes for the tower. Hand formulas only, US units turned to metric. A structural engineer must redo all of it."""
import math
from .program import *
G = 24.0                                                                    # kN/m3, reinforced concrete
FC = 70.0; FCS = 41.0; FY = 420.0; E = 4700*math.sqrt(FC)*1000              # MPa columns and walls, MPa slabs, MPa bars, kN/m2
LL = dict(market=4.8, pack=12.0, nursery=12.0, mech=9.6, greens=12.0, herbs=12.0, berries=12.0, mushrooms=12.0, lab=4.8, sky=4.8, roofplant=9.6, b1=12.0)      # kPa. 12 kPa is 250 lb/sq ft, heavy storage
SDL = 1.2
def rack_load():
    """What a full rack really weighs, kPa over the hall: trays, crop and a 40 mm film of water on 17 tiers, plus steel."""
    tier = (25+12+8)*9.81/1000; steel = 1.5; onrack = TIERS*tier + steel; return onrack, onrack*RACK_M2/((HX1-HX0)*(HY1-HY0))
def reuse_load(floors=2):
    """Added load if light floors are hung in a tall hall: steel and timber deck 2.0 kPa, partitions and finishes 1.0, people 2.4 each, plus the original slab's own people."""
    return (floors-1)*(2.0+1.0+2.4)+3.4
def trib(x, y):
    X, Y = COLX, COLY; i = X.index(x); j = Y.index(y); wx = ((X[i+1]-X[i]) if i < len(X)-1 else 0)/2 + ((X[i]-X[i-1]) if i else 0)/2; wy = ((Y[j+1]-Y[j]) if j < len(Y)-1 else .6*2)/2 + ((Y[j]-Y[j-1]) if j else .6*2)/2; return wx*wy
def wind(z, V=54.0):
    """Design wind pressure on the broad face, kPa. V in m/s, about 120 mph, risk category III, suburban exposure. Read the real value off the hazard map."""
    kz = 2.01*(max(z, 4.6)/365.8)**(2/7.0); q = .613*kz*.85*V*V/1000; return q*.85*(.8+.5)*1.0
def lateral(prog=TOWER):
    Ls = [l for l in levels(prog) if l[3] >= 0]; H = height(prog); out = []; Vb = Mb = 0
    for k, n, u, z, h in Ls: F = wind(z+h/2)*W*h; Vb += F; Mb += F*(z+h/2); out.append((k, z, h, F))
    t = .60; Iw = 0; b, d = CW, CY1-CY0                                     # one core as a tube bending north-south, 0.6 m walls, door losses 25%
    Iw = (b*d**3-(b-2*t)*(d-2*t)**3)/12*.75; I = 2*Iw*.70; w = Vb/H; top = 11*w*H**4/(120*E*I)*1000*.92   # mm, triangular load
    EI = E*I; m = 1.0*W*D*13.5/9.81/5.0; T = 2*math.pi/3.516*H**2*math.sqrt(m/EI)                          # s, uniform cantilever with mass per metre
    out2 = dict(V=Vb, M=Mb, drift=top, ratio=H*1000/top, period=T, core_stress=Mb/2*(d/2)/(Iw)/1000, slender=H/D); return out2
def outrigger(prog=TOWER):
    """Storey-deep walls at the two mechanical floors tie the cores to the outer columns. Stiffening taken as 25% off the drift, a normal range is 20 to 35%."""
    a = lateral(prog); a["drift2"] = a["drift"]*.75; a["ratio2"] = height(prog)*1000/a["drift2"]; return a
def columns(prog=TOWER):
    """Column size by level for an inner column: load from above over capacity, 2.0% steel."""
    A = trib(19.5, 9.0); P = 0; out = []
    for k, n, u, z, h in reversed(levels(prog)):
        if u in ("b2",): continue
        ll = LL.get(u, 4.8); red = .8 if ll >= 9.6 else .5; dl = SLAB*G+SDL+.6; P += A*(1.2*dl+1.6*ll*red); need = P/(.65*.80*(.85*FC*1000*(1-.02)+FY*1000*.02)); s = max(.60, math.ceil(math.sqrt(need)/.05)*.05); P += 1.2*s*s*h*G; out.append((k, round(P), round(s, 2)))
    return out[::-1]
def slab():
    """Flat plate with post-tensioning, 10.5 x 12 m inner bay. Span to depth and punching with a 3 x 3 x 0.25 m drop panel."""
    L = 12.0; w = 1.2*(SLAB*G+SDL)+1.6*12.0; c = .9; dd = SLAB+.25-.05; V = w*(10.5*10.2-(c+dd)**2); b0 = 4*(c+dd); vu = V/(b0*dd)/1000; cap = .75*.33*math.sqrt(FCS); return dict(L_over_h=L/(SLAB), wu=w, V=V, vu=vu, cap=cap, ok=vu < cap)
def foundation(prog=TOWER):
    P = 0
    for k, n, u, z, h in levels(prog): P += W*D*(SLAB*G+SDL+.6+LL.get(u, 4.8)*.6) + (2*(2*(CW+CY1-CY0)-4*.55)*.55*h*G+20*.9*.9*h*G)*1.0
    mat = 2.8; P += (W+6)*(D+8)*mat*G; q = P/((W+6)*(D+8)); lat_ = lateral(prog); M = lat_["M"]+lat_["V"]*10; e = M*6/((W+6)*(D+8)**2); relief = 10*18.5; return dict(P=P, mat=mat, area=(W+6)*(D+8), q=q, edge=q+e, net=q-relief, toe=q-e, concrete=(W+6)*(D+8)*mat)
