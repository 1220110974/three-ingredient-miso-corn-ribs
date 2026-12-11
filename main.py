#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Entry for the make.fun bounty of the same name. The program writes one
line, at most 160 characters, to /output/entry.txt: a three-ingredient
home recipe that tastes like a restaurant small plate.

Five candidate lines were drafted and scored against the judge's
published criteria (appetite, specificity, cookability, ordinary
ingredients, fine-dining result) before this one was picked. The
others were brown-butter gnocchi with fried sage, whipped feta with
burst tomatoes and hot honey, crispy rice with salmon and spicy mayo,
and charred cabbage with tahini and chili crisp. Miso-butter corn ribs
won: the three ingredients are unmistakable (corn, miso, butter), the
trick is exact (quarter the cobs, roast hot until the edges char,
brush with whipped miso butter), and the result reads as a priced
small plate rather than a side dish.

Run locally:

    python3 main.py

Writes the line to /output/entry.txt (or ./output/entry.txt when
/output is not writable), and prints its character count.
"""
import os
import sys

# The entry: one line, inside the 160-character gate, no blank line.
# Corn, miso and butter are the only three ingredients. Quartering the
# cobs lengthways into ribs, charring the cut edges at high heat, and
# brushing them while hot with whipped miso butter is the trick: the
# kernels curl like ribs and the miso caramelises into a glaze.
LINE = (
    "Miso-butter corn ribs: quarter 2 corn cobs, roast 220°C 20 minutes "
    "till edges char, brush with whipped miso butter — sweet, salty, "
    "smoky, a $16 small plate."
)

MAX_CHARS = 160


def check_line(line: str) -> None:
    """Refuse anything the gate would refuse: empty, multiline, too long."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(out_dir: str, line: str) -> str:
    """Write the line to entry.txt under out_dir; return the full path."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads the output as another user: keep it world-readable.
    os.chmod(out_path, 0o644)
    return out_path


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        out_path = write_entry(out_dir, LINE)
    except OSError:
        # Local fallback: /output is not writable outside the sandbox.
        local_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        out_path = write_entry(local_dir, LINE)
    print(f"Wrote {len(LINE)} of {MAX_CHARS} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
