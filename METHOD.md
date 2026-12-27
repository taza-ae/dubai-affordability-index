# How the Taza Dubai Affordability Index works

This is a monthly measure of how much of a modelled new one-bedroom rent a fixed pay budget covers in Dubai. Higher readings mean more coverage. A reading of 105 means the budget exceeds that rent by 5% of the rent. A reading of 95 means the budget covers 95% of the rent. The index does not count households, measure actual salaries or estimate the share of listings within budget.

## Inputs and provenance

1. **Dubai Data and Statistics Establishment (DDSE)** publishes the [Residential Rent Price Index from Ejari, table 250159075](https://data.dubai/o/dda/data-services/dataset-metadata?datasetId=250159075&download=true) through [Data.Dubai](https://data.dubai/). The initial reading on 27 December 2026 returned 161 citywide cells, seven each month from January 2025 through November 2026. [inputs/ddse.csv](inputs/ddse.csv) holds the changing snapshot. Rows are ordered by calendar month. The fields after `month` are the DDSE series “RRPI General Index”, “Units”, “Units - New”, “Units - Renew”, “Villas”, “Villas - New” and “Villas - Renew” in that order. Each is an index with 2024 equal to 100. The computation uses only `units_new` and `units_renew`. The other series help check that a month arrived in full.
2. **Dubai Land Department (DLD)** publishes [Rent Contracts](https://dubailand.gov.ae/en/open-data/real-estate-data/) on [Data.Dubai](https://data.dubai/). The annual amounts come from [Taza’s citywide rent study](https://github.com/taza-ae/dubai-rent-and-salary/blob/bd36de02a71ef9071b0d245d818328623277f1db/METHOD.md), using the 11 December 2026 release. [inputs/annual.csv](inputs/annual.csv) preserves [by_year.csv](https://raw.githubusercontent.com/taza-ae/dubai-rent-and-salary/bd36de02a71ef9071b0d245d818328623277f1db/data/by_year.csv). Each row gives the inclusive start and end dates for lease starts, size, contract count and the 25th, 50th and 75th percentiles of annual rent in AED. Each period runs December to November. The file covers three years ending November 2024, 2025 and 2026. [inputs/sensitivity.csv](inputs/sensitivity.csv) preserves [the alternative samples](https://raw.githubusercontent.com/taza-ae/dubai-rent-and-salary/bd36de02a71ef9071b0d245d818328623277f1db/data/sensitivity.csv) for the final year. It identifies each variant, its type, definition, size, count, annual median in AED and percentage difference from the main sample.

Both annual files are fixed, with SHA-256 checks in [build.py](build.py). Taza counts new registered contracts for a single residential flat, uses the register’s annualised amount and groups by the register’s size label. The main sample counts contract lines without trimming. The renewal comparison selects “Renew” on the same basis. The published quartiles use linear interpolation and are reported in whole dirhams. No lease-level records are needed to rebuild this index.

## Calculation

We use December 2025 to November 2026 for calibration. It is the first release’s most recent complete twelve-month period shared by the two inputs. The median new one-bedroom rent was AED 65,000 across 99,152 leases. The renewal median was AED 53,662 across 131,438 leases. Each anchor is a pooled median of contracts over that year.

Define `N(t)` and `R(t)` as the DDSE levels for new and renewed apartments in month t. Let `Nbar` and `Rbar` be the arithmetic means of the twelve respective monthly index readings over calibration, each month weighted equally. In the first release the means were 116.605833… and 113.48. The scale factors make the average of the twelve modelled annual rents equal the corresponding observed annual median.

```text
New annual benchmark       = 65,000 × N(t) / Nbar
Renewed annual benchmark   = 53,662 × R(t) / Rbar
Annual rent budget         = 18,000 × 12 × 0.30 = 64,800
Headline coverage points   = 100 × annual budget / new annual benchmark
Required monthly pay       = annual benchmark / (12 × chosen share)
Annual margin              = annual budget − new annual benchmark
Rent share in percent      = 100 × new annual benchmark / (12 × 18,000)
```

AED 18,000 rounds the monthly 30% threshold at the annual median to the nearest thousand. The choice intentionally tests a close case. The 30% share is a scenario chosen by Taza. There is no legal, lending or financial recommendation attached to it. The calculator uses the monthly salary or combined income the reader enters, with no adjustments for taxes, transfers or non-cash compensation. A salary increase of 1% increases coverage by 1% at any given rent.

For either DDSE series, divide this month’s reading by the reading twelve months earlier. Call that ratio `g`. The salary change needed to preserve the same rent share is `100 × (g − 1)` percent. After a hypothetical 3% raise, the relative change in rent coverage is `100 × (1.03 / g − 1)` percent. The starting salary, share and calibration level cancel in each comparison. These calculations require a complete year of prior readings. Empty CSV cells and JSON null values mark unavailable comparisons. All calculations precede rounding.

The apartment series covers multiple sizes. We apply the same new-lease multiplier to each size’s observed annual median and quartiles and the renewal multiplier to each renewal median. This holds differences between sizes and the shape of the distribution fixed within each lease type. Monthly values are modelled benchmarks. Only the annual source tables give observed rent distributions by size. The estimates before the end of the calibration year use later information.

## Output dictionary

[data.csv](data.csv) and [records.json](records.json) contain one record per calendar month.

| Field | Definition |
|---|---|
| `month` | Dubai month in YYYY-MM format |
| `affordability_index` | Coverage in points for a new one-bedroom lease at AED 18,000 monthly pay and a 30% share |
| `ddse_new`, `ddse_renew` | Observed DDSE apartment rent index levels, new and renewed, 2024 = 100 |
| `new_aed_year`, `renew_aed_year` | Modelled annual one-bedroom rent in AED for a new lease or a renewal |
| `pay_30_aed_month`, `renew_pay_30_aed_month` | Monthly pay in AED at a 30% share, new lease or renewal |
| `new_share_pct` | Percentage of AED 18,000 monthly pay absorbed by the new benchmark |
| `margin_aed_year` | AED remaining from the annual budget, negative for a shortfall |
| `new_keep_up_pct`, `renew_keep_up_pct` | Pay increase in percent needed to preserve coverage year on year |
| `coverage_change_3_new_pct`, `coverage_change_3_renew_pct` | Year-on-year percentage change in coverage with a 3% pay increase |

[models.csv](models.csv) and [interactive.json](interactive.json) give modelled annual AED for each month and size (`studio`, `1br`, `2br`, `3br`). The fields `new_p25`, `new_mid` and `new_p75` scale the observed new-lease quartiles and median. The field `renew_mid` scales the renewal median. Six decimal places preserve the calculation for the explorer. The main table rounds money to two decimals and index points to two. A one-dirham difference in displayed figures can arise from rounding.

[variants.csv](variants.csv) applies six alternative one-bedroom samples from `inputs/sensitivity.csv` labelled `reasonable`. For each month and variant it gives the calibration count (`contracts`), observed annual median (`anchor_aed_year`), modelled annual rent (`model_aed_year`), annual budget less rent (`margin_aed_year`) and coverage (`index_points`). Counts describe the reference year and repeat across months. Do not sum them. The two half-year checks use separate `period` rows from the source. Sample differences are sensitivity checks and carry no probability weights.

## Reproduce or update

Run using Python 3.9 or later with the standard library, from the package directory.

```sh
python3 build.py --check
python3 build.py
python3 notebook.py
python3 verify.py
```

The first command performs a deterministic offline comparison. The second rebuilds the tables, explorer data and controls, headline metadata and four SVG charts. The last two independently check the results. To pick up new observations from DDSE, run the next command in a working copy and review the changes.

```sh
python3 refresh.py
python3 build.py --check
python3 verify.py
```

The updater fetches the complete DDSE table without credentials. A request from outside the UAE may fail. The last month comes from the publisher and can lag the calendar. A valid unchanged response leaves files untouched. No value is carried forward for a missing month. A new month needs all seven categories, the same weights and a closed calendar month in Dubai. The updater rejects gaps, duplicates, invalid numbers, lost history, components inconsistent with their totals, index levels outside 50–300, month-to-month moves above 10% in absolute terms and revisions above 5%. These review limits flag possible schema changes or rebasing. A nonzero exit means the release needs review.

Accepted revisions replace earlier DDSE values and trigger a full rebuild, including the calibration means. The dates and DLD anchors stay fixed to avoid moving the definition every month. A new calibration requires a separate edition with a comparison of overlapping months. Monthly charts show up to the most recent 24 available readings, the annual chart keeps the three original periods, and the feature describes the first release.

## Interpretation and reuse

The index measures the rent side of a fixed-pay comparison, excluding deposits, fees, utilities, instalment schedules and other household expenses. Informal room rentals and employer housing outside the flat sample are missing. New and renewal samples differ, so a difference between them cannot be treated as a saving available on a specific home. Late registrations, contract mix and errors in size labels can change the underlying distributions. Growth in the DDSE apartment index may diverge from changes for a specific size, especially as the calibration year recedes.

Credit Dubai Data and Statistics Establishment and Dubai Land Department for the original open data and [Taza](https://taza.ae/) for the analysis. The DDSE extract and adapted tables are available under the Dubai Open Data Licence supplied on [Data.Dubai](https://data.dubai/). The two unchanged annual inputs retain [Taza’s CC BY 4.0 attribution and underlying Dubai open data terms](https://github.com/taza-ae/dubai-rent-and-salary/blob/bd36de02a71ef9071b0d245d818328623277f1db/LICENSE.md). Identify changes when reusing the tables. This independent index has no government endorsement.
