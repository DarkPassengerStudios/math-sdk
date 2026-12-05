"""Generate the reelstrip CSVs for the classic 3-reel game.

Run from the repository root:  python games/classic_3reel/make_reels.py
Each reel is a shuffled strip built from the symbol counts below. Scatters are kept at least
3 stops apart so a 3-row window never shows more than one Scatter on a reel.
"""

import csv
import os
import random

NUM_REELS = 3
NUM_ROWS = 3
SEED = 3

# Symbol counts per reel (every reel uses the same counts).
STRIPS = {
    # Base game: few wilds, scatters on all reels.
    "BR0": {"W": 2, "S": 3, "H1": 4, "H2": 6, "H3": 8, "L1": 11, "L2": 12, "L3": 14},
    # Free spins: more wilds (which carry multipliers) and high symbols.
    "FR0": {"W": 10, "S": 2, "H1": 4, "H2": 6, "H3": 8, "L1": 10, "L2": 10, "L3": 10},
    # Wild-heavy strip used only to build max-win (500x) outcomes.
    "FRWCAP": {"W": 15, "H1": 10, "H2": 10, "H3": 10, "L1": 5, "L2": 5, "L3": 5},
}


def spaced_ok(strip, symbol="S", gap=NUM_ROWS):
    """True if every pair of `symbol` stops is at least `gap` apart, wrapping around."""
    idx = [i for i, s in enumerate(strip) if s == symbol]
    n = len(strip)
    for a in idx:
        for b in idx:
            if a != b and min((a - b) % n, (b - a) % n) < gap:
                return False
    return True


def build_strip(counts, rng):
    symbols = [s for s, c in counts.items() for _ in range(c)]
    while True:
        rng.shuffle(symbols)
        if spaced_ok(symbols):
            return list(symbols)


def main():
    rng = random.Random(SEED)
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reels")
    os.makedirs(out_dir, exist_ok=True)
    for name, counts in STRIPS.items():
        reels = [build_strip(counts, rng) for _ in range(NUM_REELS)]
        with open(os.path.join(out_dir, f"{name}.csv"), "w", newline="") as f:
            writer = csv.writer(f)
            for row in zip(*reels):
                writer.writerow(row)


if __name__ == "__main__":
    main()
