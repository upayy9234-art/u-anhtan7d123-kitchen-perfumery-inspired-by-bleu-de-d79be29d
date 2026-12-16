"""Kitchen Perfumery entry: a Bleu de Chanel-inspired perfume recipe.

The grader runs this program and judges the text it writes to
/output/entry.txt (gate: UTF-8, 1 to 800 characters).

Formula design (30.0 g batch, 5.4 g oils = 18% in perfumer's alcohol,
a home-measurable eau de parfum strength on a 0.1 g scale):

- Top (1.2 g): lemon for the bright citrus opening, a little mint for
  the cool lift; mint is kept low so it never turns toothpaste-like.
- Heart (1.8 g): grapefruit carries the citrus into the middle and
  ginger adds the warm spice that keeps it from smelling like lemonade.
- Base (2.4 g): cedarwood and sandalwood give the dry woody anchor,
  incense adds a thin thread of smoke; the base is the largest share
  so the scent still reads woody hours after the citrus fades.

The weights are stored as data and the recipe text is rendered from
them, so the printed total is computed, never hand-typed wrong.
"""

import os
import sys
from pathlib import Path

# (note, grams) in pyramid order, top to base.
TOP = [("lemon oil", 0.9), ("mint oil", 0.3)]
HEART = [("grapefruit oil", 1.2), ("ginger oil", 0.6)]
BASE = [("cedarwood oil", 1.0), ("sandalwood oil", 0.9),
        ("incense (frankincense) oil", 0.5)]
ALCOHOL_G = 24.6

PUBLIC_NOTES = ("lemon", "grapefruit", "mint", "ginger",
                "cedarwood", "sandalwood", "incense")


def layer_line(label, notes):
    parts = ", ".join(f"{name} {grams:.1f} g" for name, grams in notes)
    return f"{label}: {parts}."


def recipe_text():
    oils = sum(g for _, g in TOP + HEART + BASE)
    total = oils + ALCOHOL_G
    strength = round(100 * oils / total)
    lines = [
        f"Blue Hour, a Bleu-inspired kitchen perfume "
        f"({total:.0f} g, {strength}% oils; use a 0.1 g scale)",
        layer_line("Top", TOP),
        layer_line("Heart", HEART),
        layer_line("Base", BASE),
        f"Plus perfumer's alcohol (96%) {ALCOHOL_G:.1f} g. "
        f"Total {total:.1f} g.",
        "Weigh base oils into a clean dark glass bottle, add the "
        "heart, then the top, and swirl 30 seconds. Pour in the "
        "alcohol slowly, cap, and shake gently for a minute. Rest it "
        "cool and dark for 14 days, shaking once a day for the first "
        "week, then rest 2 days before use. Store capped, "
        "away from heat and flame.",
        "Patch test: dab a little on your inner arm, wait 24 hours, "
        "and do not use it if the skin itches or reddens; keep "
        "citrus-sprayed skin out of strong sun that day.",
    ]
    return "\n".join(lines)


def validate(text):
    """Raise if the text would fail the gate or miss a brief element."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1 to 800 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = text.lower()
    for note in PUBLIC_NOTES:
        if note not in lowered:
            raise ValueError(f"missing public note: {note}")
    for needle in (" g", "14 days", "patch test"):
        if needle not in lowered:
            raise ValueError(f"missing required element: {needle}")
    if not lowered.rstrip().endswith("that day."):
        raise ValueError("entry must end with the patch-test safety note")
    return text


def output_path(argv):
    if len(argv) > 1:
        return Path(argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv):
    text = validate(recipe_text())
    out = output_path(argv)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
