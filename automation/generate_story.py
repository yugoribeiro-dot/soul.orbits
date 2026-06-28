"""
soul.orbits — generate today's daily-transit story.

Reads today's sky via kerykeion, picks the most "newsworthy" beat
(Moon ingress > major slow aspect > Moon position), and outputs:
  content/stories/<YYYY-MM-DD>.yaml
  content/stories/<YYYY-MM-DD>.md
  content/stories/images/<YYYY-MM-DD>.png (rendered after)

Usage:
    python generate_story.py [YYYY-MM-DD]
    (default: today UTC)
"""
import sys
from pathlib import Path
from datetime import date, datetime, timezone
from kerykeion import AstrologicalSubject

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "content" / "stories"
OUT_DIR.mkdir(parents=True, exist_ok=True)

GLYPHS = {
    "Sun": "☉", "Moon": "☽", "Mercury": "☿", "Venus": "♀", "Mars": "♂",
    "Jupiter": "♃", "Saturn": "♄", "Uranus": "♅", "Neptune": "♆", "Pluto": "♇",
}
SIGN_GLYPHS = {
    "Ari": "♈", "Tau": "♉", "Gem": "♊", "Can": "♋", "Leo": "♌", "Vir": "♍",
    "Lib": "♎", "Sco": "♏", "Sag": "♐", "Cap": "♑", "Aqu": "♒", "Pis": "♓",
}
SIGN_NAMES = {
    "Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer",
    "Leo": "Leo", "Vir": "Virgo", "Lib": "Libra", "Sco": "Scorpio",
    "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius", "Pis": "Pisces",
}
SIGN_INVITATIONS = {
    "Ari": "Move. Don't think first.",
    "Tau": "Stay with what's slow.",
    "Gem": "Say it out loud.",
    "Can": "Let yourself feel it.",
    "Leo": "Take up the space.",
    "Vir": "Finish the small thing.",
    "Lib": "Choose, even if uneven.",
    "Sco": "Look where you don't want to.",
    "Sag": "Aim further than reasonable.",
    "Cap": "Build the structure.",
    "Aqu": "Step outside the script.",
    "Pis": "Don't force the shape.",
}


def sky_at(d: date):
    dt = datetime(d.year, d.month, d.day, 12, 0, tzinfo=timezone.utc)
    s = AstrologicalSubject(
        name="sky", year=dt.year, month=dt.month, day=dt.day,
        hour=12, minute=0, lat=0.0, lng=0.0, tz_str="UTC",
        city="Greenwich", online=False, geonames_username=None,
    )
    return s


def moon_sign(d: date) -> str:
    return sky_at(d).moon.sign


def detect_ingress(d: date) -> tuple[str, str] | None:
    """If today the Moon enters a new sign vs yesterday, return (planet, sign)."""
    from datetime import timedelta
    yesterday = d - timedelta(days=1)
    for planet in ["moon", "sun", "mercury", "venus", "mars", "jupiter", "saturn"]:
        s_today = getattr(sky_at(d), planet)
        s_yest = getattr(sky_at(yesterday), planet)
        if s_today.sign != s_yest.sign:
            return planet.capitalize(), s_today.sign
    return None


def build_story(d: date) -> dict:
    ingress = detect_ingress(d)
    if ingress:
        planet, sign = ingress
        sign_full = SIGN_NAMES[sign]
        return {
            "label": "TODAY",
            "glyph": GLYPHS.get(planet, "✦") + " " + SIGN_GLYPHS.get(sign, "✦"),
            "headline": f"{planet} enters {sign_full}.",
            "subline": SIGN_INVITATIONS[sign],
            "question": f"How does {sign_full} live in you?",
        }
    moon = moon_sign(d)
    moon_full = SIGN_NAMES[moon]
    return {
        "label": "TODAY",
        "glyph": "☽ " + SIGN_GLYPHS[moon],
        "headline": f"Moon in {moon_full}.",
        "subline": SIGN_INVITATIONS[moon],
        "question": f"Notice {moon_full.lower()} in your day.",
    }


def write_files(d: date, data: dict) -> tuple[Path, Path]:
    iso = d.isoformat()
    yaml_path = OUT_DIR / f"{iso}.yaml"
    md_path = OUT_DIR / f"{iso}.md"

    yaml_content = (
        "template: story_daily_transit\n"
        "fields:\n"
        f"  label: {data['label']!s}\n"
        f"  glyph: \"{data['glyph']}\"\n"
        f"  headline: {data['headline']!r}\n"
        f"  subline: {data['subline']!r}\n"
        f"  question: {data['question']!r}\n"
        "  starfield: \"\"\n"
    )
    yaml_path.write_text(yaml_content, encoding="utf-8")

    md_path.write_text(
        f"# Story — {iso}\n\n**Auto-generated daily transit story.**\n\n"
        f"- Glyph: `{data['glyph']}`\n"
        f"- Headline: {data['headline']}\n"
        f"- Subline: {data['subline']}\n"
        f"- Question: {data['question']}\n",
        encoding="utf-8",
    )
    return yaml_path, md_path


def main():
    if len(sys.argv) > 1:
        d = date.fromisoformat(sys.argv[1])
    else:
        d = datetime.now(timezone.utc).date()
    data = build_story(d)
    yaml_path, md_path = write_files(d, data)
    print(f"generated: {yaml_path}")
    print(f"           {md_path}")
    print(f"  headline: {data['headline']}")
    print(f"  subline:  {data['subline']}")


if __name__ == "__main__":
    main()
