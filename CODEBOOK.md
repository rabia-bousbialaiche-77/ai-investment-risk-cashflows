# Codebook and processing notes

## Units and records

Every file is comma-separated text, encoded in UTF-8 with a byte-order mark (BOM) and a decimal point. The suffix `_m` means millions of current US dollars, `_pct` a percentage on a 0–100 scale that can be exceeded, and `_pp` percentage points. An empty value in a growth-rate field means that the previous period is missing from the group. Outputs show at most six decimal places.

| Field | Meaning |
|---|---|
| firm | AMZN Amazon, GOOG Alphabet, META Meta Platforms, MSFT Microsoft |
| start, end, year | Start and end of the period in ISO format, and the year in which it ends |
| window | FY fiscal year; 9M January–September; H2 July–December; Q3 July–September. The last two refer to the calendar year |
| capex_m | Total cash purchases of, or additions to, property and equipment as a positive value, before sale proceeds and incentives. Non-cash items are excluded |
| ocf_m | Net cash provided by operating activities |
| source, url | Source key and its link in the transcribed data file |
| method | `reported` from the financial statements, or `bridge` for the calendar period derived for Microsoft |
| source_ids, source_urls | Source key, or formula of source keys, and their links in order, separated by a vertical bar |
| gap_m | Purchases minus operating cash flow. A positive value is an accounting deficit, a negative value a surplus |
| ratio_pct, weight_pct | Purchases divided by operating cash flow times 100, and the firm's share of pooled operating cash flow in the same period |
| mean_pct | Equal-weighted mean of the firm ratios. The aggregate `ratio_pct` in the aggregates file is the ratio of the summed numerator to the summed denominator |
| capex_yoy_pct, ocf_yoy_pct | Change from the corresponding previous period: 100 × (ratio of the two values − 1) |

## Input files

- **data/reported.csv** contains 35 records. For each firm, the 2020–2022 columns were transcribed from the 2022 report and the 2023–2025 columns from the 2025 report. Microsoft's fiscal 2026, six records from the January–September disclosures of the other three firms and four auxiliary Microsoft records were added, for a total of 70 financial values. Parentheses around purchases in the statements denote cash outflows; only their sign was reversed. The gross purchases line is used even where a firm reports a different net measure in its management discussion.
- **data/supplement.csv** holds Amazon's proceeds from property and equipment sales and incentives in both windows (line item *Proceeds from property and equipment sales and incentives*), and Meta's commitments from the *Leases* note on leases that have not yet commenced. Meta's commitments are a multi-year contractual balance in billions of dollars and are not included in the cash totals.
- **data/scenarios.csv** gives the input `key`, its `horizon`, `value`, `unit`, `precision` (rounding attribute) and `source`. Losses are recorded as positive magnitudes that are subtracted from the baseline when units match. The value 3.0 is an arithmetic rounding of the phrase "nearly three". The USD 1.7 trillion amount is not added to the growth loss. The IMF figures for 2028 are levels relative to a baseline. Direct and total effects are not summed.
- **data/sources.csv** links each `id` to its title or line-item locator (`title_or_locator`), its `url` and the date it was `accessed`. Source B2 is a republication of source B1; source I2 is a chapter of report I1. A republication is not treated as independent evidence.

## Period alignment and decomposition

For both purchases and operating cash flow at Microsoft, the six months ending in the previous December are subtracted from the fiscal year ending in June, and the quarter ending in September of the target year is then added. Fiscal 2026 is excluded from the annual trend because it is an auxiliary input. The two January–September windows are not combined with full years. The triple `window`, `year` and `firm` is a unique key in the panel file.

- **contributions** reports, in `delta_capex_m`, `delta_ocf_m` and `delta_gap_m`, the change in each item between January–September 2025 and 2026. `share_delta_capex_pct` measures the firm's share of the total increase. `within_pp` equals the firm's average weight (as a fraction) times the change in its ratio in points; `composition_pp` equals its average ratio (in per cent) times the change in its weight (as a fraction). The program sums the two terms and checks that they match the total change before rounding.
- **exclusions** recomputes the aggregate ratio after dropping the `omitted` firm from both periods. `ratio_2025_pct` and `ratio_2026_pct` give the two ratios and `change_pp` their difference.
- **alternative** reports `amzn_net_m`, Amazon's purchases net of proceeds (Amazon only), followed by the adjusted total `adjusted_total_m` and its ratio.
- **stress** crosses a change in operating cash flow `ocf_change_pct` of −10, 0 and +10 with a cut in purchases `capex_cut_pct` of 0, 5, 10 and 20. `break_even_cut_pct` is the cut, relative to original spending, that brings the gap to zero. A negative value means there is room to increase spending before break-even.
- **growth** gives the growth `baseline` and the shock `case`. `loss_pp` is subtracted from `base_pct` to obtain `remaining_pct`. Changing the baseline is an arithmetic sensitivity exercise only.

## Scope of verification

The tests check the computations and file checksums. An independent check of the transcription requires going back to the original links and matching column dates. No causal effects are estimated, and no numerical probability is assigned to any scenario.
