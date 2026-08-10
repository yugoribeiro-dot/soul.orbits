# -*- coding: utf-8 -*-
"""Cross-checks the installed astrology engines against BirthHour's validated
reference chart: Lisboa, 1990-06-15 14:30 local (13:30 UT) ->
Asc ~5.6 Libra (185.6), MC ~6.4 Cancer (96.4), per the site's astro.ts."""
from datetime import datetime, timezone

LAT, LNG = 38.7167, -9.1333
UT = datetime(1990, 6, 15, 13, 30, tzinfo=timezone.utc)
SIGNS = ["Carneiro", "Touro", "Gémeos", "Caranguejo", "Leão", "Virgem",
         "Balança", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]

def fmt(lon):
    return f"{SIGNS[int(lon // 30) % 12]} {lon % 30:.2f}"

print("Referência BirthHour: Asc Balança 5.6 · MC Caranguejo 6.4 · (astro.ts, validado)")

# --- pyswisseph -----------------------------------------------------------
import swisseph as swe
jd = swe.julday(UT.year, UT.month, UT.day, UT.hour + UT.minute / 60)
cusps, ascmc = swe.houses(jd, LAT, LNG, b'P')
sun = swe.calc_ut(jd, swe.SUN)[0][0]
moon = swe.calc_ut(jd, swe.MOON)[0][0]
print(f"pyswisseph  : Asc {fmt(ascmc[0])} · MC {fmt(ascmc[1])} · Sol {fmt(sun)} · Lua {fmt(moon)}")

# --- skyfield (posições; Asc não é nativo — só planetas) ------------------
from skyfield.api import load
from skyfield.framelib import ecliptic_frame
ts = load.timescale()
t = ts.from_datetime(UT)
eph = load('de421.bsp')
earth = eph['earth']
def sky_lon(body):
    astrometric = earth.at(t).observe(eph[body]).apparent()
    _, lon, _ = astrometric.frame_latlon(ecliptic_frame)
    return lon.degrees
print(f"skyfield    : Sol {fmt(sky_lon('sun'))} · Lua {fmt(sky_lon('moon'))} (JPL DE421)")

# --- kerykeion ------------------------------------------------------------
from kerykeion import AstrologicalSubject
k = AstrologicalSubject("Ref", 1990, 6, 15, 14, 30, lng=LNG, lat=LAT,
                        tz_str="Europe/Lisbon", city="Lisboa", online=False)
print(f"kerykeion   : Asc {k.first_house.sign} {k.first_house.position:.2f} · Sol {k.sun.sign} {k.sun.position:.2f} · Lua {k.moon.sign} {k.moon.position:.2f}")

# --- immanuel -------------------------------------------------------------
from immanuel import charts
subject = charts.Subject(date_time='1990-06-15 14:30', latitude=LAT, longitude=LNG, timezone='Europe/Lisbon')
natal = charts.Natal(subject)
asc = next(o for o in natal.objects.values() if getattr(o, 'name', '') == 'Asc')
sun_i = next(o for o in natal.objects.values() if getattr(o, 'name', '') == 'Sun')
print(f"immanuel    : Asc {asc.sign.name} {asc.sign_longitude.raw:.2f} · Sol {sun_i.sign.name} {sun_i.sign_longitude.raw:.2f}")
