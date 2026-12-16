# AI investment risk, corporate cash flows and global growth

## Data and replication code, version 1.0.0

Version 1.0.0; data compiled on 16 December 2026.

The package contains financial line items from the disclosures of Amazon, Alphabet, Meta Platforms and Microsoft, the computations of the study and the published macroeconomic scenarios it uses. Start with the [firm-level panel](results/panel.csv), and see the [codebook](CODEBOOK.md) for variable definitions.

This replication package contains 35 reported company-period pairs of cash purchases of property and equipment and operating cash flow, taken from 14 disclosures. The analysis uses 24 fiscal firm-years (2020–2025) and eight matched January–September observations (2025 and 2026). Microsoft calendar values are reconstructed from three reports per period. These windows overlap: do not stack them as independent annual observations. Scenario magnitudes are attributed inputs, including a rounded severe-case proxy.

**Limits of use.** Purchases of assets cover all business activities of the firms; the series does not measure AI investment alone. The scenarios are not observed losses or estimates of the probability of a crisis. Neither the code of the Bloomberg Economics model (Global SHOK) nor the reports of the original sources are reproduced here.

### Reproducing the results

Unzip the archive and open a terminal in the folder that contains the scripts. Use Python 3.9 or later; no internet connection or external packages are needed.

```bash
python reproduce.py
python verify.py
```

The first command rewrites only the derived tables in `results/`. The second checks the integrity of the core files and the checksums of the outputs in the distributed version (`SHA256SUMS.txt`). If you modify the data, work on a separate copy and expect the checksums to differ. Do not run Python with assertions disabled (`-O`).

January–September 2026 purchases, reported and derived together, total USD 496,723 million against USD 497,983 million of operating cash flow, a ratio of 99.746979%. Amounts shown in the article in billions are these values divided by 1,000. Use the unrounded values for computation. Results are UTF-8 CSV files with a BOM, comma separators and decimal points.

### Map of results

| Exhibit in the study | Results file |
|---|---|
| Table 1 and Figure 1 | [aggregates.csv](results/aggregates.csv) — annual rows, then the two January–September windows |
| Table 2 | [panel.csv](results/panel.csv), with the total from the aggregates file |
| Table 3 | [contributions.csv](results/contributions.csv) and [exclusions.csv](results/exclusions.csv) |
| Amazon net-purchases check | [alternative.csv](results/alternative.csv) |
| Table 4 and Figure 3 (stress grid) | [stress.csv](results/stress.csv) |
| Table 5 | [growth.csv](results/growth.csv) and [scenarios.csv](data/scenarios.csv) |
| Links to statement line items and references | [sources.csv](data/sources.csv) |

The three figures of the English manuscript are in `figures/` (PDF): fiscal-year trend, January–September coverage ratios, and the stress-test grid.

### Contents

- `data/` — transcribed inputs (`reported.csv`, `supplement.csv`, `scenarios.csv`, `sources.csv`)
- `results/` — derived tables written by `reproduce.py`
- `figures/` — figures of the study
- `reproduce.py`, `verify.py` — replication and verification scripts (Python standard library only)
- `CODEBOOK.md` — variable definitions and processing notes
- `metadata.json`, `CITATION.cff` — descriptive metadata and citation
- `LICENSE` (MIT, code), `LICENSE-DATA.md` (CC BY 4.0, data and documentation)
- `SHA256SUMS.txt` — checksums used by `verify.py`

### Citation and rights

**Author:** Rabia Bousbia Laiche (ORCID [0000-0002-0150-4310](https://orcid.org/0000-0002-0150-4310)), University of El Oued, Algeria.

**Dataset DOI:** [10.5281/zenodo.25306431](https://doi.org/10.5281/zenodo.25306431)  
**Code repository:** <https://github.com/rabia-bousbialaiche-77/ai-investment-risk-cashflows>

Please cite as:

Bousbia Laiche, R. (2026). *AI investment risk and operating cash flow in four US technology firms, 2020–2026: Data and replication code* (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25306431

**Licences.** The compiled data, results tables, figures and documentation are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0; see `LICENSE-DATA.md`). The code (`reproduce.py`, `verify.py`) is released under the MIT licence (see `LICENSE`). The underlying company figures come from public filings and reports of Amazon, Alphabet, Meta Platforms and Microsoft, and the scenario magnitudes from the publications listed in `data/sources.csv`; cite those original sources when you use their figures. The compiler claims no ownership of the source reports.

**Related article.** The data support the study *Risks of an AI investment bust and their transmission to global growth: an analysis of cash flows and financial stress tests, 2020–2026, with scenarios for 2027* (Arabic original and English version, under review). AI assistance was used for extraction, drafting and code generation; all figures were checked against the source filings.
