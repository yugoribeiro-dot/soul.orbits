#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BirthHour — Leitura Pessoal dos Eclipses de Agosto 2026
Gerador: dados de nascimento -> relatório markdown personalizado.

Uso:
  python3 eclipse_report.py --name "Nome" --date 1990-03-15 --time 10:20 \
      --lat 38.7167 --lng -9.1333 --tz Europe/Lisbon --out relatorio.md

Cidades atalho: --city Lisboa|Porto|Madrid|SaoPaulo|Rio (dispensa lat/lng/tz)
Requer: pyswisseph. Sem rede, sem API.
"""
import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

import swisseph as swe

import interpretacoes_pt as I

CITIES = {
    "lisboa": (38.7167, -9.1333, "Europe/Lisbon"),
    "porto": (41.1496, -8.6110, "Europe/Lisbon"),
    "madrid": (40.4168, -3.7038, "Europe/Madrid"),
    "saopaulo": (-23.5505, -46.6333, "America/Sao_Paulo"),
    "rio": (-22.9068, -43.1729, "America/Sao_Paulo"),
}

SIGNS_PT = ["Áries", "Touro", "Gémeos", "Caranguejo", "Leão", "Virgem",
            "Balança", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"]

PLANETS = [
    ("sun", swe.SUN, "Sol"), ("moon", swe.MOON, "Lua"), ("mercury", swe.MERCURY, "Mercúrio"),
    ("venus", swe.VENUS, "Vénus"), ("mars", swe.MARS, "Marte"), ("jupiter", swe.JUPITER, "Júpiter"),
    ("saturn", swe.SATURN, "Saturno"), ("uranus", swe.URANUS, "Urano"),
    ("neptune", swe.NEPTUNE, "Neptuno"), ("pluto", swe.PLUTO, "Plutão"),
]

# Momentos exactos das sizígias (UTC), pré-calculados com Swiss Ephemeris
SOLAR_ECLIPSE_JD = swe.julday(2026, 8, 12, 17 + 36 / 60 + 43 / 3600)
LUNAR_ECLIPSE_JD = swe.julday(2026, 8, 28, 4 + 18 / 60 + 32 / 3600)

ASPECTS = [("conjunction", 0), ("opposition", 180), ("square", 90),
           ("trine", 120), ("sextile", 60)]
ASPECT_PT = {"conjunction": "conjunção", "opposition": "oposição",
             "square": "quadratura", "trine": "trígono", "sextile": "sextil"}
MAX_ORB = 5.0


def fmt_deg(lon):
    sign = int(lon // 30)
    deg = lon % 30
    d = int(deg)
    m = int(round((deg - d) * 60))
    if m == 60:
        d, m = d + 1, 0
    return f"{d}°{m:02d}' {SIGNS_PT[sign]}"


def natal_chart(date_str, time_str, lat, lng, tzname):
    local = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M").replace(
        tzinfo=ZoneInfo(tzname))
    ut = local.astimezone(ZoneInfo("UTC"))
    jd = swe.julday(ut.year, ut.month, ut.day, ut.hour + ut.minute / 60 + ut.second / 3600)
    chart = {"jd": jd, "points": {}}
    for key, pid, label in PLANETS:
        pos = swe.calc_ut(jd, pid)[0]
        chart["points"][key] = {"lon": pos[0], "label": label}
    cusps, ascmc = swe.houses(jd, lat, lng, b"P")
    chart["cusps"] = list(cusps)          # 12 cúspides, index 0 = casa 1
    chart["points"]["asc"] = {"lon": ascmc[0], "label": "Ascendente"}
    chart["points"]["mc"] = {"lon": ascmc[1], "label": "Meio-do-Céu"}
    return chart


def house_of(lon, cusps):
    """Casa Placidus (1-12) de uma longitude."""
    for i in range(12):
        a = cusps[i]
        b = cusps[(i + 1) % 12]
        if a <= b:
            if a <= lon < b:
                return i + 1
        else:  # wrap 360
            if lon >= a or lon < b:
                return i + 1
    return 12


def aspects_to_natal(ecl_lon, chart):
    """Aspectos do ponto do eclipse aos pontos natais, ordenados por orbe."""
    found = []
    for key, data in chart["points"].items():
        for name, angle in ASPECTS:
            delta = abs((ecl_lon - data["lon"] + 180) % 360 - 180)
            orb = abs(delta - angle)
            if orb <= MAX_ORB:
                found.append({"point": key, "label": data["label"],
                              "aspect": name, "orb": orb})
    found.sort(key=lambda x: x["orb"])
    # um aspecto por ponto natal (o mais apertado)
    seen, out = set(), []
    for a in found:
        if a["point"] not in seen:
            seen.add(a["point"])
            out.append(a)
    return out


def aspect_paragraphs(aspect_list, limit=4):
    """Parágrafos interpretativos para os aspectos mais apertados."""
    out = []
    for a in aspect_list[:limit]:
        if a["point"] not in I.PONTO_SIGNIFICADO:
            continue
        verbo, corpo = I.ASPECTO_TOM[a["aspect"]]
        # contracção correcta: "faz oposição a" + "o teu X" -> "ao teu X"
        sig = I.PONTO_SIGNIFICADO[a["point"]]
        if verbo.endswith(" a"):
            if sig.startswith("**o "):
                verbo, sig = verbo[:-2] + " ao", sig.replace("**o ", "**", 1)
            elif sig.startswith("**a "):
                verbo, sig = verbo[:-2] + " à", sig.replace("**a ", "**", 1)
        forca = ("**contacto exacto — dos mais fortes do teu ano**" if a["orb"] < 1.5
                 else "contacto forte" if a["orb"] < 3 else "contacto subtil")
        out.append(
            f"O eclipse {verbo} {sig} "
            f"({ASPECT_PT[a['aspect']]}, orbe {a['orb']:.1f}° — {forca}). {corpo}"
        )
    return out


def build_report(name, date_str, time_str, lat, lng, tzname, place_label):
    chart = natal_chart(date_str, time_str, lat, lng, tzname)

    sun_solar = swe.calc_ut(SOLAR_ECLIPSE_JD, swe.SUN)[0][0]
    sun_lunar = swe.calc_ut(LUNAR_ECLIPSE_JD, swe.SUN)[0][0]
    moon_lunar = swe.calc_ut(LUNAR_ECLIPSE_JD, swe.MOON)[0][0]

    solar_house = house_of(sun_solar, chart["cusps"])
    lunar_moon_house = house_of(moon_lunar, chart["cusps"])
    lunar_sun_house = house_of(sun_lunar, chart["cusps"])

    solar_aspects = aspects_to_natal(sun_solar, chart)
    lunar_aspects = aspects_to_natal(moon_lunar, chart)

    L = []
    L.append(f"# Os teus eclipses de agosto de 2026\n")
    L.append(f"### Leitura pessoal para {name}\n")
    L.append(f"*Nascimento: {date_str} às {time_str}, {place_label} · "
             f"Ascendente {fmt_deg(chart['points']['asc']['lon'])} · "
             f"Sol {fmt_deg(chart['points']['sun']['lon'])} · "
             f"Lua {fmt_deg(chart['points']['moon']['lon'])}*\n")
    L.append(I.INTRO)

    # ---- Solar ----
    L.append("## Eclipse solar total — 12 de agosto\n")
    L.append(f"*Lua Nova a {fmt_deg(sun_solar)}, na tua **Casa {solar_house}**.*\n")
    L.append(I.SOLAR_CASA[solar_house] + "\n")
    paras = aspect_paragraphs(solar_aspects)
    if paras:
        L.append("### Como toca no teu mapa\n")
        L.append("\n\n".join(paras) + "\n")
    else:
        L.append("Este eclipse não faz contactos apertados com os teus pontos natais — "
                 "a sua influência em ti é mais ambiente do que evento. O tema da casa "
                 "acima descreve o palco; a intensidade será moderada.\n")

    # ---- Lunar ----
    L.append("## Eclipse lunar — 28 de agosto\n")
    L.append(f"*Lua Cheia com a Lua a {fmt_deg(moon_lunar)} (Casa {lunar_moon_house}) "
             f"e o Sol a {fmt_deg(sun_lunar)} (Casa {lunar_sun_house}).*\n")
    L.append(I.LUNAR_EIXO[lunar_moon_house] + "\n")
    paras = aspect_paragraphs(lunar_aspects)
    if paras:
        L.append("### Como toca no teu mapa\n")
        L.append("\n\n".join(paras) + "\n")

    L.append(I.ARCO)

    # ---- Perguntas ----
    L.append("## Três perguntas para o teu diário\n")
    L.append(
        f"1. O que é que, na área da tua Casa {solar_house}, já estava maduro antes de agosto — "
        "e eu fingia que não via?\n"
        f"2. Se o eclipse lunar vier fechar um capítulo no eixo Casa {lunar_moon_house}–"
        f"Casa {(lunar_moon_house + 5) % 12 + 1}, o que é que eu ganharia em deixá-lo fechar?\n"
        "3. Que decisão estou tentado a tomar *durante* os eclipses que ganharia em esperar duas semanas?\n"
    )
    L.append(I.METODO)
    return "\n".join(L)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True)
    p.add_argument("--date", required=True, help="YYYY-MM-DD")
    p.add_argument("--time", required=True, help="HH:MM local")
    p.add_argument("--city")
    p.add_argument("--lat", type=float)
    p.add_argument("--lng", type=float)
    p.add_argument("--tz")
    p.add_argument("--out", default="relatorio_eclipse.md")
    a = p.parse_args()

    if a.city:
        key = a.city.lower().replace(" ", "").replace("ã", "a")
        if key not in CITIES:
            sys.exit(f"Cidade desconhecida: {a.city}. Usa --lat --lng --tz.")
        lat, lng, tz = CITIES[key]
        place = a.city
    else:
        if a.lat is None or a.lng is None or not a.tz:
            sys.exit("Fornece --city ou o trio --lat --lng --tz.")
        lat, lng, tz = a.lat, a.lng, a.tz
        place = f"{lat:.2f}, {lng:.2f}"

    md = build_report(a.name, a.date, a.time, lat, lng, tz, place)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"OK -> {a.out}")


if __name__ == "__main__":
    main()
