# Reproducing data in "Interpretable AI-guided discovery of degradable ionizable lipids with enhanced hepatic mRNA delivery in vivo" with a random number generator

**Summary**

- All 520 values of the "±SD" column of Supplementary Data 1 (the zeta-potential SD of each lipid formulation in the 520-member AMD library, cells C2:C521) equal, at the printed two decimals, the output of NumPy's legacy generator after `np.random.seed(42)`.
- Recipe: `np.random.uniform(0.2, 1.0, 520)`, rounded to two decimals, taken from uniform draws 1030-1549 of the seed-42 stream (after one 32-bit word and 1030 earlier uniform draws whose use is not known). Row No. *i* is draw 1029 + *i*.
- The paper presents the file as measurements: "zeta-potential measurements showed that the majority of formulations remained near-neutral under physiological conditions (Fig. 2g; Supplementary Data 1)" (Results), and the file is described as "Zeta-potential measurements for the 520-member AMD lipid library". No simulation of these values is mentioned.
- The match is specific: no other stream position from 0 to 3000 matches more than 17 of the 520 cells, and no other seed from 0 to 999 more than 15. The 520 SDs are spread evenly over 0.20-1.00 and do not follow the size of the mean (r = 0.014 against |mean|).
- The "Mean Zeta potential (mV)" column next to them, and the size and PDI values of Supplementary Data 2, are not reproduced by any generator found.

## Paper

Zhen Zhang, Yongbo Ren, Deqiang Kong, Jindong Feng, Kaiyi Hu, Xinyun Xu, Fukang Deng, Peixia Li, Jiuao Wang, Wenhui Huang, Guodan Wei, Yang Su, Ying Tan, Shuixing Zhang, Xiaodan Sun, Feiyu Kang, Hao Yan. "Interpretable AI-guided discovery of degradable ionizable lipids with enhanced hepatic mRNA delivery in vivo". *Nature Communications* 17 (2026), article 11561. DOI [10.1038/s41467-026-78635-1](https://doi.org/10.1038/s41467-026-78635-1). Europe PMC: [PMC13748640](https://europepmc.org/article/PMC/PMC13748640).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at https://doi.org/10.1038/s41467-026-78635-1 and download **Supplementary Data 1** (file `41467_2026_78635_MOESM3_ESM.xlsx`) from its Supplementary information section; the same file is in the PMC Open Access copy at https://pmc-oa-opendata.s3.amazonaws.com/PMC13748640.1/41467_2026_78635_MOESM3_ESM.xlsx. In sheet `Sheet1` the columns are `No.`, `Mean Zeta potential (mV)` and `±SD`, with 520 rows. The values reproduced here are column `±SD`, cells C2:C521. `supplementary_data_1_zeta_potential.csv` in this repository is a transcription of the whole sheet (A1:C521), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2026-PMC13748640-10.1038--s41467-026-78635-1-lipid-zeta-potentials.git
   cd Nature-Communications-2026-PMC13748640-10.1038--s41467-026-78635-1-lipid-zeta-potentials
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` and `np.random.uniform` use), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Data 1 (41467_2026_78635_MOESM3_ESM.xlsx), Sheet1, column '±SD', cells C2:C521
   NumPy RandomState(42): one 32-bit word, then uniform draws 1030-1549 as uniform(0.2, 1.0)
   largest |published - generated|: 0.0050 (half the printed step: 0.005)
   520 of 520 cells reproduced (two decimals, NumPy RandomState(42)).
   ```
   Success is the last line `520 of 520 cells reproduced` and exit status 0. The script writes `compare.csv` with the published value, the exact generated value and the difference for every one of the 520 cells.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   np.random.randint(0, 2**16)          # one 32-bit word
   np.random.random_sample(1030)        # draws 0-1029
   sd = np.random.uniform(0.2, 1.0, 520)
   print(np.round(sd[:5], 2))
   print(np.round(sd[-3:], 2))
   ```
   Output:
   ```
   [0.72 0.49 0.65 0.58 0.91]
   [0.5  0.62 0.29]
   ```
   These equal the `±SD` cells of Sheet1 for No. 1 (C2, 0.72), No. 2 (C3, 0.49), No. 3 (C4, 0.65), No. 4 (C5, 0.58) and No. 5 (C6, 0.91), and for No. 518 (C519, 0.5), No. 519 (C520, 0.62) and No. 520 (C521, 0.29).

## Dataset

The paper builds "the AMD library as a 40 × 13 modular matrix comprising 40 amine heads (H1–H40) and 13 degradable tails (T1–T13)" (Results) and screens its 520 lipids in HeLa cells. It then characterises the formulations: "Most AMD LNPs formed nanoparticles within a narrow nanoscale size range and with low dispersity (Fig. 2f; Supplementary Data 2), while zeta-potential measurements showed that the majority of formulations remained near-neutral under physiological conditions (Fig. 2g; Supplementary Data 1)" (Results, "The AMD library defines a broad yet learnable delivery space").

- The Fig. 2 legend says panels f and g show "Global physicochemical properties of the library, including hydrodynamic diameter, polydispersity index (PDI) (f), and zeta potential (g), with most formulations showing near-neutral surface charge".
- Methods ("Physicochemical and structural characterization of LNPs"): "Hydrodynamic diameter, polydispersity index (PDI), and zeta potential were measured with a Zetasizer Nano ZS90 (Malvern Instruments)."
- The "Description of Additional Supplementary Files" lists Supplementary Data 1 as "Zeta-potential measurements for the 520-member AMD lipid library" and Supplementary Data 2 as "Hydrodynamic diameter and polydispersity-index measurements for the 520-member AMD lipid library".
- The paper's simulations are molecular dynamics of three lead lipids ("MD simulations were performed using GROMACS 2025.02", Methods) and the machine-learning splits; neither concerns the library's zeta potentials. The number of zeta-potential replicates per library formulation is not stated.

## Finding

```python
import numpy as np

np.random.seed(42)

# Draws made before the SD column; what they were used for is not known
np.random.randint(0, 2**16)            # one 32-bit word of the stream
np.random.random_sample(1030)          # uniform draws 0-1029

# Supplementary Data 1, Sheet1, column "±SD" (zeta-potential SD, mV), lipids No. 1-520
sd = np.random.uniform(0.2, 1.0, 520)  # uniform draws 1030-1549
sd = np.round(sd, 2)

for number in range(1, 521):
    print(number, sd[number - 1])
```

- **Distribution.** Uniform on [0.2, 1.0) mV, `0.2 + 0.8 * u`, rounded to two decimals. The printed values run from 0.20 to 1.00 (observation 1).
- **Stream positions.** One seed-42 stream: one 32-bit word, then 1030 uniform draws not identified, then draws 1030-1549 for rows No. 1-520 in order. No row is skipped.
- **Derived columns.** None. The SDs are not used in any other column of the file.
- **Not reproduced.** The neighbouring "Mean Zeta potential (mV)" column (see "Not explained").
- The article does not say that any value of Supplementary Data 1 was simulated.

To run and check it, see "How to reproduce".

## Published vs generated values

First and last five lipids, from `compare.csv` (generated values rounded to two decimals as printed). All 520 cells are in `compare.csv`.

<table>
<tr><th rowspan="2">No.</th><th rowspan="2">cell</th><th rowspan="2">draw</th><th rowspan="2">Mean Zeta potential (mV)<br>(not reproduced)</th><th colspan="2">±SD</th></tr>
<tr><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>C2</td><td>1030</td><td>5.03</td><td>0.72</td><td>0.72</td></tr>
<tr><td>2</td><td>C3</td><td>1031</td><td>-2.22</td><td>0.49</td><td>0.49</td></tr>
<tr><td>3</td><td>C4</td><td>1032</td><td>-3.73</td><td>0.65</td><td>0.65</td></tr>
<tr><td>4</td><td>C5</td><td>1033</td><td>-4.8</td><td>0.58</td><td>0.58</td></tr>
<tr><td>5</td><td>C6</td><td>1034</td><td>-3.08</td><td>0.91</td><td>0.91</td></tr>
<tr><td colspan="6">No. 6-515: see compare.csv</td></tr>
<tr><td>516</td><td>C517</td><td>1545</td><td>-1.5</td><td>0.27</td><td>0.27</td></tr>
<tr><td>517</td><td>C518</td><td>1546</td><td>-2.82</td><td>0.85</td><td>0.85</td></tr>
<tr><td>518</td><td>C519</td><td>1547</td><td>2.12</td><td>0.5</td><td>0.50</td></tr>
<tr><td>519</td><td>C520</td><td>1548</td><td>2.81</td><td>0.62</td><td>0.62</td></tr>
<tr><td>520</td><td>C521</td><td>1549</td><td>-2.2</td><td>0.29</td><td>0.29</td></tr>
</table>

## Supporting observations

`python checks.py` prints these, numbered as here.

1. **The SDs are spread evenly over 0.2-1.0.** Min 0.20, max 1.00, mean 0.605, SD 0.231; a uniform distribution on [0.2, 1.0] has mean 0.600 and SD 0.231. Counts per 0.1 bin: 72, 52, 49, 77, 80, 54, 73, 63.
2. **The SDs do not follow the means.** r = 0.014 between SD and |mean|, and r = 0.028 against the mean. The median SD is 0.67 for the 62 formulations with |mean| ≥ 5 mV and 0.62 for the other 458.
3. **The stream position is specific.** With the extra 32-bit word, skip 1030 matches 520 of 520 cells; every other skip from 0 to 3000 matches at most 17 (median 6). Without the extra word, no skip from 0 to 3000 matches more than 16.
4. **The seed is specific.** The same recipe with each seed from 0 to 999 other than 42 matches at most 15 of 520 cells (median 6).
5. **The mean column is not a seed-42 normal or uniform block.** 453 of the 520 means lie in [-6, 0.5] mV, and 67 lie outside, from -14.40 to 14.60 mV. Those 453 means correlate with no 520-value window of the seed-42 normal stream (largest |r| = 0.185 over all four alignments and windows starting at 0-2480). The 520 means correlate with no window of the 1030 uniform draws that precede the SD block (largest |r| = 0.139).
6. **Fig. 2g's label.** The panel is labelled "-5~1 mV: ~90%". From the file, 447 of 520 means (86.0%) lie in [-5, 1] mV.
7. **Supplementary Data 2** (size 64.98-173.49 nm, PDI 0.10-0.50) is not reproduced by any generator found (see "Not explained"). PDI counts per 0.05 bin from 0.10 to 0.50 are 72, 51, 59, 78, 45, 68, 95, 52. PDI and size correlate with the zeta SDs at r = -0.052 and -0.036. Their largest |r| with any 520-value window of the seed-42 stream is 0.186 (size) and 0.191 (PDI).
8. **Source Data, sheet "Supplementary Fig. 19"** (25 lipids, three values each of size, zeta potential and PDI; `source_data_supplementary_fig19.csv`). All 75 size values end in one of the three-decimal runs 123, 234, 345, 456, 567, 678 or 789. Seven of the 1,000 possible endings are such runs, so about 0.5 such values would be expected by chance. None of the 75 zeta values ends in such a run. No generator is involved here; the observation is listed because it concerns the same paper's particle-characterisation data.

## Figure

The reproduced SDs belong to Supplementary Data 1, which the Results cite for Fig. 2g. Fig. 2g plots one point per lipid at its mean zeta potential against lipid number, with no error bars, so the SD column is not drawn in any figure and there is nothing to overlay. Observation 6 compares the panel's printed label with the file's means.

## Not explained

- **The 1030 uniform draws and one 32-bit word before the SD block.** The SD column starts at uniform draw 1030 after one extra 32-bit word (for example one `np.random.randint` call, or a `shuffle` or `choice` that used an odd number of words). In the simplest program they fill one prior call, but what produced them was not found. They are not the mean column as a plain normal or uniform block (observation 5).
- **"Mean Zeta potential (mV)" (520 cells).** Not reproduced. Most means cluster between about -6 and 0.5 mV, with 67 spread out to ±15 mV. A plain normal or uniform block of the seed-42 stream does not give them (observation 5). A CPU `rngdetect screen` of the column on its own, against the main index (34,246 streams from 1,105 seeds, NumPy, Python, R, MATLAB and Stata generators), found no match, in its standard and its `--deep` mode (output in `screen/out/` and `screen/out_deep/`). The same screen of the `±SD` column, run as a positive control, finds the seed-42 block at draw 1030.
- **Supplementary Data 2 (size and PDI, 1,040 cells).** Not reproduced. The same screens of each column found no match (`screen/`), and the largest correlation with any 520-value uniform or normal window of the seed-42 stream is |r| = 0.186 for size and 0.191 for PDI (observation 7).
- **Supplementary Fig. 19 values** (observation 8) are not reproduced by a generator and were not screened.

## Open checks

- Find the program that consumed the first 1030 uniform draws and the extra 32-bit word: a mixture recipe for the mean column (for example a normal centre with uniformly spread outliers at chosen rows), or other files of the paper.
- Screen the Source Data workbook's other sheets (Supplementary Figs. 19 and 24, the Fig. 4 and Fig. 6 sheets) for exact generator matches.
- Compare with the Peer Review file and the Supplementary Information PDF for any statement on how the library zeta potentials were measured or summarised (number of replicates per formulation).
- Search for an earlier version of the work (preprint or thesis); none was searched for here.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- NumPy's legacy `RandomState` makes each uniform double from two 32-bit words of the Mersenne Twister. `randint(0, 2**16)` uses one word, so after it every later double is built from a word pair shifted by one word relative to a freshly seeded stream. That is why the extra word is needed (observation 3). Any earlier calls that used an odd total number of words, followed by doubles, give the same alignment; 1030 doubles and one word make 2,061 words before the SD block.
- `np.random.uniform(0.2, 1.0, n)` returns `0.2 + 0.8 * u` for `u = random_sample()`. `replay.py` counts a cell as reproduced when |published − generated| ≤ 0.005, i.e. when the generated value rounds to the printed two decimals. The largest difference, printed as 0.0050, is 0.00498 (No. 193: generated 0.785016, printed 0.79; see `compare.csv`).
- Excel stores the column as numbers with "General" format, so "0.5" is printed for 0.50 and "1" for 1.00.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_78635_MOESM3_ESM.xlsx  | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `0.2 + 0.8 * np.random.random_sample(1550)` | — | 1030–1549 | 520 of 520 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `supplementary_data_1_zeta_potential.csv` | transcription of Supplementary Data 1, Sheet1 (A1:C521) |
| `supplementary_data_2_size_pdi.csv` | transcription of Supplementary Data 2, Sheet1 (A1:C521) |
| `source_data_supplementary_fig19.csv` | transcription of the Source Data sheet "Supplementary Fig. 19"; the sheet's three unlabelled values per property are named rep 1-3 here |
| `replay.py` | regenerates the 520 SDs with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, exact generated value and difference for each of the 520 cells |
| `checks.py` | the supporting observations above |
| `screen/` | input CSVs and output JSONs of the CPU `rngdetect screen` of the mean, size and PDI columns, and of the `±SD` column as a positive control (`out/` standard, `out_deep/` with `--deep`) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "National Natural Science Foundation of China (National Science Foundation of China)", award "No. 52402347" (recipient Hao Yan); "the Scientific Research Startup Funds of Tsinghua Shenzhen International Graduate School (grant no. QD2023016C to H.Y.), and the Cross-disciplinary Research and Innovation Fund of Tsinghua Shenzhen International Graduate School (grant no. JC2023004 to H.Y.)."
