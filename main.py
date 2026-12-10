#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes one DIY recipe that rebuilds the Dior Sauvage scent at home from
its public notes (bergamot top; Sichuan pepper, lavender and star anise
heart; ambroxan and vanilla base) to /output/entry.txt (1-1000 chars).
"""

import os
import sys

RECIPE = (
    "DIY Sauvage-style cologne \u2014 100 ml at ~15% strength.\n"
    "\n"
    "Concentrate (15 ml): bergamot 2.0 ml, lavender 1.2 ml, Sichuan "
    "pepper CO2 extract 0.5 ml, star anise 0.3 ml, ambroxan 0.8 g, vanilla "
    "absolute 0.6 ml, perfumer's alcohol 9.6 ml.\n"
    "\n"
    "Mix in a dark glass bottle: dissolve ambroxan in the alcohol, add "
    "vanilla, then lavender, pepper and star anise, bergamot last. Cap "
    "and shake.\n"
    "\n"
    "Macerate 4 weeks in a cool, dark place, shaking once a week, until "
    "the pepper bite softens into the lavender. Then add 85 ml "
    "perfumer's alcohol, rest 48 hours, and chill-filter through a "
    "coffee filter into a spray bottle. Wear-test one spray on skin "
    "before gifting or decanting.\n"
    "\n"
    "Safety: patch-test on your inner arm and wait 24 hours; keep "
    "alcohol away from flame; mix with ventilation; store upright, "
    "away from heat and light."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = RECIPE.strip()
    if not text:
        print("error: recipe is empty", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(f"error: recipe is {len(text)} chars, over the 1000 limit",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
