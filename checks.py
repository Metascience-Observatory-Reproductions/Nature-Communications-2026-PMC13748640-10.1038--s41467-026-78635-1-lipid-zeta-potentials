"""Consistency checks for Supplementary Data 1 and 2 of Zhang et al. 2026 (Nat. Commun. 17:11561).

Reads the transcriptions in this repository (no rngdetect, no files under sources/) and prints
numbered observations. Observations 3 and 4 use NumPy's legacy generator only to count how
specific the seed-42 match is.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
d1 = list(csv.DictReader(open(HERE / "supplementary_data_1_zeta_potential.csv", encoding="utf-8")))
d2 = list(csv.DictReader(open(HERE / "supplementary_data_2_size_pdi.csv", encoding="utf-8")))
mean = np.array([float(r["Mean Zeta potential (mV)"]) for r in d1])
sd = np.array([float(r["±SD"]) for r in d1])
size = np.array([float(r["Size (nm)"]) for r in d2])
pdi = np.array([float(r["PDI"]) for r in d2])
N = len(sd)


def matches(seed, skip, w1=True):
    """Cells of the SD column equal to round(uniform(0.2, 1.0), 2) after `skip` uniform draws."""
    rs = np.random.RandomState(seed)
    if w1:
        rs.randint(0, 2**16)
    rs.random_sample(skip)
    g = rs.uniform(0.2, 1.0, N)
    return int(np.sum(np.abs(sd - g) <= 0.005 + 1e-9))


print(f"1. Range and spread of the '±SD' column (n = {N}).")
print(f"   min {sd.min():.2f}, max {sd.max():.2f}, mean {sd.mean():.3f}, SD {sd.std(ddof=1):.3f}"
      f" (uniform on [0.2, 1.0]: mean 0.600, SD {0.8 / np.sqrt(12):.3f})")
counts = np.histogram(sd, bins=np.linspace(0.2, 1.0, 9))[0]
print("   counts per 0.1 bin from 0.2 to 1.0:", ", ".join(str(c) for c in counts))

absr = np.corrcoef(sd, np.abs(mean))[0, 1]
r = np.corrcoef(sd, mean)[0, 1]
print("\n2. The SDs do not follow the means.")
print(f"   r(SD, |mean|) = {absr:.3f}; r(SD, mean) = {r:.3f}")
big = np.abs(mean) >= 5
print(f"   median SD where |mean| >= 5 mV: {np.median(sd[big]):.2f} (n = {big.sum()});"
      f" where |mean| < 5 mV: {np.median(sd[~big]):.2f} (n = {(~big).sum()})")

print("\n3. Specificity of the stream position (seed 42, one 32-bit word first).")
here = matches(42, 1030)
others = [matches(42, k) for k in range(0, 3001) if k != 1030]
print(f"   skip 1030: {here} of {N} cells; any other skip from 0 to 3000: at most {max(others)} of {N}"
      f" (median {int(np.median(others))})")
no_w1 = max(matches(42, k, w1=False) for k in range(0, 3001))
print(f"   without the extra 32-bit word, any skip from 0 to 3000: at most {no_w1} of {N}")

print("\n4. Specificity of the seed (same recipe: one word, skip 1030, uniform(0.2, 1.0)).")
seeds = [matches(s, 1030) for s in range(0, 1000) if s != 42]
print(f"   seeds 0-999 other than 42: at most {max(seeds)} of {N} (median {int(np.median(seeds))})")

print("\n5. The 'Mean Zeta potential (mV)' column is not reproduced.")
central = (mean >= -6) & (mean <= 0.5)
print(f"   {central.sum()} of {N} means lie in [-6, 0.5] mV; {N - central.sum()} lie outside, from"
      f" {mean.min():.2f} to {mean.max():.2f} mV")
best = 0.0
for word in (False, True):
    for odd in (False, True):
        rs = np.random.RandomState(42)
        if word:
            rs.randint(0, 2**16)
        if odd:
            rs.random_sample()
        z = rs.standard_normal(3000)
        for k in range(0, 3000 - N + 1):
            best = max(best, abs(np.corrcoef(z[k:k + N][central], mean[central])[0, 1]))
print(f"   largest |r| between those {central.sum()} means and any 520-value window of the seed-42"
      f" normal stream (all four word/double alignments, windows starting at 0-2480): {best:.3f}")
rs = np.random.RandomState(42)
rs.randint(0, 2**16)
u = rs.random_sample(1030)
best_u = max(abs(np.corrcoef(u[k:k + N], mean)[0, 1]) for k in range(0, 1030 - N + 1))
print(f"   largest |r| between the 520 means and any 520-value window of the 1030 uniform draws"
      f" that precede the SD block: {best_u:.3f}")

print("\n6. Fig. 2g label '-5~1 mV: ~90%' recomputed from the 'Mean Zeta potential (mV)' column.")
inside = (mean >= -5) & (mean <= 1)
print(f"   {inside.sum()} of {N} means ({100 * inside.mean():.1f}%) lie in [-5, 1] mV")

print("\n7. Supplementary Data 2 (size and PDI), plotted in Fig. 2f; no generator match found.")
print(f"   Size (nm): min {size.min():.2f}, max {size.max():.2f}; PDI: min {pdi.min():.2f}, max {pdi.max():.2f}")
pc = np.histogram(pdi, bins=np.linspace(0.1, 0.5, 9))[0]
print("   PDI counts per 0.05 bin from 0.10 to 0.50:", ", ".join(str(c) for c in pc))
print(f"   r(PDI, zeta SD) = {np.corrcoef(pdi, sd)[0, 1]:.3f}; r(size, zeta SD) = {np.corrcoef(size, sd)[0, 1]:.3f}")
best = {"size": 0.0, "PDI": 0.0}
for word in (False, True):
    for kind in ("uniform", "normal", "normal-odd"):
        rs = np.random.RandomState(42)
        if word:
            rs.randint(0, 2**16)
        if kind == "normal-odd":
            rs.random_sample()
        x = rs.random_sample(6000) if kind == "uniform" else rs.standard_normal(4000)
        for name, v in (("size", size), ("PDI", pdi)):
            for k in range(0, len(x) - N + 1):
                best[name] = max(best[name], abs(np.corrcoef(x[k:k + N], v)[0, 1]))
print(f"   largest |r| with any 520-value window of the seed-42 stream (uniform windows starting at"
      f" 0-5480, normal windows at 0-3480, with and without the extra word):"
      f" size {best['size']:.3f}, PDI {best['PDI']:.3f}")

print("\n8. Source Data, sheet 'Supplementary Fig. 19' (25 lipids x 3 values of size, zeta and PDI).")
f19 = list(csv.DictReader(open(HERE / "source_data_supplementary_fig19.csv", encoding="utf-8")))
sizes = [r[f"Size (nm) rep {k}"] for r in f19 for k in (1, 2, 3)]
runs = {"123", "234", "345", "456", "567", "678", "789"}
dec = [s.split(".")[1] if "." in s else "" for s in sizes]
n_run = sum(x in runs for x in dec)
print(f"   {n_run} of {len(sizes)} size values have the three decimals 123, 234, 345, 456, 567, 678 or 789"
      f" (7 of 1000 three-digit endings, so about {len(sizes) * 7 / 1000:.1f} expected by chance)")
print("   decimals of the size values:", " ".join(dec))
zs = [r[f"Zeta (mV) rep {k}"] for r in f19 for k in (1, 2, 3)]
zd = [s.split(".")[1] if "." in s else "" for s in zs]
print(f"   zeta values with those decimal runs: {sum(x in runs for x in zd)} of {len(zs)}")
