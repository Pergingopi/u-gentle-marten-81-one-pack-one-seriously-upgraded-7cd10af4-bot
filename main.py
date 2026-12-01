#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the recipe entry to <output>/entry.txt.

The output directory is taken from the OUTPUT_DIR environment variable,
or from the first command-line argument, defaulting to /output.

A single NoodleBowl object carries the whole recipe: the title, the four
amount groups, the timed method steps, the two variations and the three
tips. Its build_entry method assembles them into the entry text, so each
required part of the bounty can be checked on its own while the published
entry stays exactly the same. The finished text is 991 characters, inside
the gate's 1-1000.
"""

import os
import shutil
import sys
from pathlib import Path


class NoodleBowl:
    """One pack of instant noodles, upgraded, as structured data."""

    title = "MISO CHILLI-CRISP NOODLES \u2014 1 pack"

    # Each amount group is (label, items); every item already carries its
    # exact amount, so nothing in the bowl is left vague.
    amount_groups = [
        ("Broth", [
            "1 tbsp miso",
            "1 tsp chilli crisp",
            "1 tsp rice vinegar",
            "1 tsp sesame oil",
            "1/2 tsp sugar",
            "plus the pack sachet",
        ]),
        ("Protein", ["1 egg", "60 g firm tofu"]),
        ("Veg", ["1 spring onion", "40 g peas", "20 g spinach"]),
        ("Toppings", ["1 tsp sesame seeds", "chilli crisp to taste"]),
    ]

    # One sentence per method step, in the order they are done, each with
    # its time and heat so a beginner can follow it with one pot and one pan.
    method_steps = [
        "Boil 500 ml water; cook noodles 2 min, drain, save 100 ml.",
        "Boil the egg 6 1/2 min; chill 2 min, peel, halve.",
        "Fry tofu cubes in 1 tsp oil, medium heat, 2 min a side, until golden.",
        "Whisk sachet, miso, vinegar, oil and sugar into the hot water off the boil.",
        "Bowl noodles, add broth, top with tofu, peas, spinach, egg, onion, sesame, chilli crisp.",
    ]

    # Each variation is (name, body): a swap that keeps the one-pack frame.
    variations = [
        ("Peanut fire", "swap miso for 1 tbsp peanut butter, double chilli crisp"),
        ("Green", "swap peas for 40 g edamame, add lime zest"),
    ]

    # Each tip is one sentence, without its trailing full stop.
    tips = [
        "Undercook noodles 30 seconds \u2014 they finish in the broth, stay springy",
        "Never boil miso \u2014 stir in off the boil so it stays sweet",
        "Taste first \u2014 sachet plus miso is salty; vinegar lifts it",
    ]

    def amounts(self) -> str:
        """Render the four amount groups as one paragraph."""
        parts = [f"{label}: {', '.join(items)}" for label, items in self.amount_groups]
        return ". ".join(parts) + "."

    def method(self) -> str:
        numbered = [f"{i}. {step}" for i, step in enumerate(self.method_steps, 1)]
        return "\n".join(numbered)

    def variations_text(self) -> str:
        parts = [f"({i}) {name} \u2014 {body}"
                 for i, (name, body) in enumerate(self.variations, 1)]
        return "Variations: " + ". ".join(parts) + "."

    def tips_text(self) -> str:
        parts = [f"({i}) {tip}" for i, tip in enumerate(self.tips, 1)]
        return "Tips: " + ". ".join(parts) + "."

    def build_entry(self) -> str:
        sections = [
            self.title,
            self.amounts(),
            self.method(),
            self.variations_text(),
            self.tips_text(),
        ]
        return "\n\n".join(sections)


ENTRY = NoodleBowl().build_entry()


def resolve_output_dir() -> Path:
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("/output")


def clear_contents(directory: Path) -> None:
    """Remove only the contents of the directory, never the directory itself."""
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> int:
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        raise SystemExit("entry must be 1-1000 non-whitespace characters")

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    clear_contents(out_dir)

    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
