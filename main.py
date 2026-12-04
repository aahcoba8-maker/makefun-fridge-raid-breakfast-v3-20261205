#!/usr/bin/env python3
"""Fridge Raid Breakfast v3 -- Jammy Egg Yogurt Crunch Toast.

Builds one complete 10-minute, high-protein student breakfast recipe
and writes it to /output/entry.txt (and to $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set). Python standard library only, no network,
deterministic. Run: python3 main.py
"""

import os
from pathlib import Path

TITLE = "Jammy Egg Yogurt Crunch Toast"

# (display line, protein grams, short label for the protein breakdown)
INGREDIENTS = [
    ("2 large eggs", 12, "2 eggs"),
    ("150 g Greek yogurt", 15, "yogurt"),
    ("1 slice bread", 4, "bread"),
    ("30 g rolled oats", 4, "oats"),
    ("20 g cheddar, grated", 5, "cheddar"),
    ("1 tsp paprika", 0, None),
    ("1 tsp oil", 0, None),
    ("Salt, a pinch", 0, None),
]

# (minutes, instruction)
STEPS = [
    (1, "Put the kettle on to boil. Stir the paprika into the oil and grate the cheddar."),
    (1, "Toast the bread and oats in a dry pan over medium-high heat until golden and crisp, then tip onto a plate."),
    (6, "Put the eggs in the same pan, cover with the boiling water and a pinch of salt, and simmer 6 minutes for jammy yolks. Meanwhile, spread the yogurt thickly over the toast."),
    (1, "Drain the eggs, shock in cold water, peel, and halve them."),
    (1, "Lay the egg halves on the yogurt, scatter the oats and cheddar over the top, drizzle with the paprika oil, and serve."),
]

MAX_CHARS = 1000
MAX_MINUTES = 10


def build_entry() -> str:
    total_minutes = sum(m for m, _ in STEPS)
    assert total_minutes <= MAX_MINUTES, f"steps total {total_minutes} min > {MAX_MINUTES}"

    protein = sum(p for _, p, _ in INGREDIENTS)
    breakdown = " + ".join(
        f"{label} {p} g" for _, p, label in INGREDIENTS if label is not None
    )

    lines = [TITLE, "", "Ingredients"]
    lines += [f"- {name}" for name, _, _ in INGREDIENTS]
    lines += ["", "Steps"]
    lines += [f"{i}. ({m} min) {text}" for i, (m, text) in enumerate(STEPS, 1)]
    lines += ["", f"Protein: about {protein} g per serving ({breakdown})."]
    text = "\n".join(lines) + "\n"

    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    assert text.strip(), "entry must not be only whitespace"
    return text


def validate_entry(text: str) -> None:
    """Final gate right before any file is written: refuse bad output."""
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    assert "Protein:" in text, "entry is missing its protein line"
    assert "Ingredients" in text and "Steps" in text, "entry is missing a section"


def main() -> None:
    text = build_entry()
    validate_entry(text)
    destinations = [Path("/output/entry.txt")]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        destinations.append(Path(out_dir) / "entry.txt")
    for dest in destinations:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        print(f"wrote {dest} ({len(text)} chars)")
    total_minutes = sum(m for m, _ in STEPS)
    protein = sum(p for _, p, _ in INGREDIENTS)
    print(f"steps: {len(STEPS)}, total time: {total_minutes} min, protein: about {protein} g")


if __name__ == "__main__":
    main()
