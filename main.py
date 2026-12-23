"""Kitchen-table Santal 33 style perfume, printed as a beginner recipe.

The formula is sandalwood-led: creamy woods carry the blend, cardamom
adds warm spice on top, iris and violet soften the middle, and ambrox,
leather, papyrus (cypriol) and cedar give the dry, soft-leather base.
Amounts are grams for one 100g batch and sum to exactly 100.0.
Running this writes the recipe to entry.txt in the output folder
(MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output) and prints it.
"""

import os
from pathlib import Path

TITLE = "Santal 33 at the Kitchen Table (100g batch)"
GEAR = "You need a 0.1g scale, a clean glass bottle, and:"

# (ingredient label, grams as printed) -- order is the weighing order.
FORMULA = [
    ("Perfumer's alcohol (190-proof)", "79"),
    ("Sandalwood fragrance oil", "9"),
    ("Cedarwood essential oil", "3.5"),
    ("Ambroxan powder (ambrox note)", "2"),
    ("Leather fragrance oil", "1.8"),
    ("Iris (orris) fragrance oil", "1.5"),
    ("Cardamom essential oil", "1.2"),
    ("Violet fragrance oil", "1"),
    ("Cypriol oil (dry papyrus note)", "1"),
]

# Mixing order matters: dissolve the powder first, lay the heavy base
# notes down next, and keep the bright spice for last.
METHOD = [
    "Pour alcohol into the bottle; stir in ambroxan until dissolved.",
    "Add base first: sandalwood, cedar, leather, cypriol. Swirl gently.",
    "Add iris and violet, then cardamom last so its spice stays bright.",
    "Cap, shake 30 seconds. Store cool and dark, shaking daily.",
    "Macerate/cure 2-4 weeks before bottling; the woods turn creamy, "
    "leather softens.",
]

CHARACTER = (
    "Creamy sandalwood, warm spice, powdery flowers, dry woods, "
    "soft leather."
)
SAFETY = (
    "Safety: patch-test first: dab a drop inside your elbow, wait 24 "
    "hours, skip if red or itchy. Keep from eyes, flames, children "
    "and pets; never on broken skin."
)


def total_grams():
    """Batch check: the printed grams must add up to 100."""
    return sum(float(grams) for _label, grams in FORMULA)


def render_recipe():
    lines = [TITLE, "", GEAR]
    lines += [f"- {label}: {grams}g" for label, grams in FORMULA]
    lines += ["", "Steps:"]
    lines += [f"{n}. {step}" for n, step in enumerate(METHOD, start=1)]
    lines += ["", CHARACTER, SAFETY]
    return "\n".join(lines)


def output_dir():
    """Where the harness expects entry.txt, with local fallbacks."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if os.environ.get(var):
            return Path(os.environ[var])
    return Path("/output")


def main():
    assert abs(total_grams() - 100.0) < 1e-9, total_grams()
    recipe = render_recipe()
    assert 1 <= len(recipe) <= 1000, len(recipe)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(recipe, encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    main()
