"""Where the sun lands on the building. Monthly mean method: Erbs diffuse split, Collares-Pereira and Rabl hourly shape, isotropic sky, 0.2 ground reflection."""
import math
from .program import SITE
GHI = [1.9, 2.8, 3.9, 4.8, 5.7, 6.2, 6.1, 5.4, 4.3, 3.1, 2.0, 1.6]          # kWh/m2 a day on flat ground, typical for the New York area. Replace with a weather file before design
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; MID = [17, 47, 75, 105, 135, 162, 198, 228, 258, 288, 318, 344]
r = math.radians
def decl(n): return 23.45*math.sin(r(360*(284+n)/365))
def sunset(lat, d): return math.degrees(math.acos(max(-1, min(1, -math.tan(r(lat))*math.tan(r(d))))))
def pos(lat, d, w):
    """Altitude and azimuth from south (west positive), degrees."""
    s = math.sin(r(lat))*math.sin(r(d)) + math.cos(r(lat))*math.cos(r(d))*math.cos(r(w)); a = math.asin(s)
    y = math.cos(r(d))*math.sin(r(w)); x = math.cos(r(w))*math.sin(r(lat))*math.cos(r(d)) - math.sin(r(d))*math.cos(r(lat)); return math.degrees(a), math.degrees(math.atan2(y, x))
def month(m, tilt, az, lat=SITE["lat"], step=5):
    """Mean daily kWh/m2 on a plane. az from south: 0 south, -90 east, 90 west, 180 north."""
    n = MID[m]; d = decl(n); ws = sunset(lat, d); H = GHI[m]
    H0 = 24/math.pi*1.367*(1+.033*math.cos(r(360*n/365)))*(math.cos(r(lat))*math.cos(r(d))*math.sin(r(ws)) + r(ws)*math.sin(r(lat))*math.sin(r(d))); k = H/H0
    fd = (1.391-3.560*k+4.189*k**2-2.137*k**3) if ws <= 81.4 else (1.311-3.022*k+3.427*k**2-1.821*k**3); a = .409+.5016*math.sin(r(ws-60)); b = .6609-.4767*math.sin(r(ws-60)); den = math.sin(r(ws))-r(ws)*math.cos(r(ws)); tot = 0; w = -ws+step/2
    while w < ws:
        rd = math.pi/24*(math.cos(r(w))-math.cos(r(ws)))/den; rt = rd*(a+b*math.cos(r(w))); dh = step/15; I, Id = H*rt*dh, H*fd*rd*dh; alt, azs = pos(lat, d, w)
        ci = math.sin(r(alt))*math.cos(r(tilt)) + math.cos(r(alt))*math.sin(r(tilt))*math.cos(r(azs-az)); Rb = max(0, ci)/max(math.sin(r(alt)), .05)
        tot += max(I-Id, 0)*Rb + Id*(1+math.cos(r(tilt)))/2 + I*.2*(1-math.cos(r(tilt)))/2; w += step
    return tot
def year(tilt, az): return sum(month(m, tilt, az)*DAYS[m] for m in range(12))
MOL = 2.06*3.6                                                              # mol of plant light in a kWh of sunshine
def dli_side(m, trans=.62, h=9.5, depth=28.2, w=42.0):
    """Mean daily light mol/m2 on the floor of a tall hall glazed only on its south and north walls, for comparison with roof glass."""
    return (month(m, 90, 0)+month(m, 90, 180))*w*h*trans*MOL/(w*depth)
FACES = {"South": (90, 0), "East": (90, -90), "West": (90, 90), "North": (90, 180), "Flat roof": (0, 0), "PV awning, 35 degrees": (35, 0)}
