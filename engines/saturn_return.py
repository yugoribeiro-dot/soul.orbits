# -*- coding: utf-8 -*-
"""Saturn-return finder for BirthHour fulfilment.

Given a birth moment (UT), prints the natal Saturn longitude and every exact
pass of transiting Saturn over that degree in the first two returns (~29 and
~58 years), including the extra passes caused by retrogradation.

Usage:
  python3 saturn_return.py 1990-06-15 13:30
"""
import sys
from datetime import datetime, timedelta, timezone

import swisseph as swe

SIGNS = ["Carneiro", "Touro", "Gémeos", "Caranguejo", "Leão", "Virgem",
         "Balança", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]


def jd_of(dt):
    return swe.julday(dt.year, dt.month, dt.day, dt.hour + dt.minute / 60)


def saturn_lon(jd):
    return swe.calc_ut(jd, swe.SATURN)[0][0]


def fmt(lon):
    return f"{SIGNS[int(lon // 30) % 12]} {lon % 30:.2f}°"


def signed_delta(a, b):
    """Shortest signed distance a->b in degrees."""
    d = (b - a + 180) % 360 - 180
    return d


def find_passes(birth_ut, window_years=62):
    jd0 = jd_of(birth_ut)
    natal = saturn_lon(jd0)
    passes = []
    step = 5  # days — Saturn moves ~0.03-0.12°/day, 5d steps never skip a crossing
    t = birth_ut + timedelta(days=365)  # skip the birth moment itself
    end = birth_ut + timedelta(days=int(window_years * 365.25))
    prev = signed_delta(natal, saturn_lon(jd_of(t)))
    while t < end:
        t2 = t + timedelta(days=step)
        cur = signed_delta(natal, saturn_lon(jd_of(t2)))
        # sign flip near 0 = conjunction (the return); the flip at ±180 is the
        # opposition wrap — a different milestone, not this product.
        if (prev == 0 or (prev < 0) != (cur < 0)) and abs(prev) < 90:
            # bisect to the hour
            lo, hi = t, t2
            for _ in range(24):
                mid = lo + (hi - lo) / 2
                dm = signed_delta(natal, saturn_lon(jd_of(mid)))
                if (dm < 0) == (prev < 0):
                    lo = mid
                else:
                    hi = mid
            passes.append(lo + (hi - lo) / 2)
        prev, t = cur, t2
    return natal, passes


if __name__ == "__main__":
    date_s, time_s = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "12:00"
    birth = datetime.fromisoformat(f"{date_s}T{time_s}").replace(tzinfo=timezone.utc)
    natal, passes = find_passes(birth)
    print(f"Saturno natal: {fmt(natal)}")
    for p in passes:
        age = (p - birth).days / 365.25
        retro = swe.calc_ut(jd_of(p), swe.SATURN)[0][3] < 0
        print(f"  passagem: {p:%Y-%m-%d %H:%M} UT · idade {age:.1f} · {'retrógrado' if retro else 'directo'}")
