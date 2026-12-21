"""Regenerate the "±SD" column of Supplementary Data 1 (zeta potential of the 520-member AMD
lipid library) from NumPy's legacy generator seeded with 42, and compare every cell with the
published value.

Recipe (one program, draws in order):
    np.random.seed(42)
    np.random.randint(0, 2**16)            # one 32-bit word (what consumed it is not known)
    np.random.random_sample(1030)          # uniform draws 0-1029 (what used them is not known)
    sd = np.random.uniform(0.2, 1.0, 520)  # uniform draws 1030-1549 -> rows No. 1-520
    printed = round(sd, 2)

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every one of the 520 cells equals the generated value at the printed precision
(two decimals).
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SKIP = 1030          # uniform draws before the SD block
N = 520              # lipids No. 1-520

# --- the generating recipe --------------------------------------------------------------
rs = np.random.RandomState(42)          # = np.random.seed(42)
rs.randint(0, 2**16)                    # consumes one 32-bit word of the stream
rs.random_sample(SKIP)                  # uniform draws 0-1029
sd = rs.uniform(0.2, 1.0, N)            # uniform draws 1030-1549 = 0.2 + 0.8 * u

# --- compare with the transcription of Supplementary Data 1 -----------------------------
rows = list(csv.DictReader(open(HERE / "supplementary_data_1_zeta_potential.csv", encoding="utf-8")))
assert len(rows) == N
out = []
n_ok = 0
bad = []
max_diff = 0.0
for i, r in enumerate(rows):
    no = int(r["No."])
    assert no == i + 1
    pub = float(r["±SD"])
    g = float(sd[i])
    d = pub - g
    ok = abs(d) <= 0.005 + 1e-9          # the generated value rounds to the printed 2 decimals
    n_ok += ok
    if not ok:
        bad.append((no, pub, g))
    max_diff = max(max_diff, abs(d))
    out.append({"No.": no, "sheet_cell": f"Sheet1!C{no + 1}", "draw": SKIP + i,
                "±SD_published": r["±SD"], "±SD_generated": repr(g),
                "±SD_diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Supplementary Data 1 (41467_2026_78635_MOESM3_ESM.xlsx), Sheet1, column '±SD', cells C2:C521")
print(f"NumPy RandomState(42): one 32-bit word, then uniform draws {SKIP}-{SKIP + N - 1} as uniform(0.2, 1.0)")
print(f"largest |published - generated|: {max_diff:.4f} (half the printed step: 0.005)")
for no, pub, g in bad:
    print(f"MISMATCH: No. {no}: published {pub}, generated {g!r}")
print(f"{n_ok} of {N} cells reproduced (two decimals, NumPy RandomState(42)).")
sys.exit(0 if n_ok == N else 1)
