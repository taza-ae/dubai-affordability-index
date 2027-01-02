<p align="center"><a href="https://taza.ae/research/studies/dubai-affordability-index/?utm_source=github&utm_medium=referral&utm_campaign=dubai-affordability-index&utm_content=cover"><img src="cover.jpg" alt="In November 2026, the Taza Dubai Affordability Index stood at 100.35 points. To spend 30% of pay on the modelled new one-bedroom lease, a renter would need AED 17,937 a month against the index’s AED 18,000 salary assumption." width="100%"></a></p>

# Taza Dubai Affordability Index

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25676968.svg)](https://doi.org/10.5281/zenodo.25676968) &nbsp; **January 2025 to November 2026** · [Dubai indices](https://taza-ae-dubai-indices.static.hf.space/) · [Read the study on Taza](https://taza.ae/research/studies/dubai-affordability-index/) · [Research library](https://taza.ae/research/studies/)

**[Open the calculator](https://taza.ae/research/desk/dubai-affordability-index/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-affordability-index) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

### Latest reading · 2026-11

**100.35 index points** · One-bedroom rent covered by a fixed budget

In November 2026, the Taza Dubai Affordability Index stood at 100.35 points. To spend 30% of pay on the modelled new one-bedroom lease, a renter would need AED 17,937 a month against the index’s AED 18,000 salary assumption.

100 = AED 64,800 covers the modelled annual rent on a new one-bedroom lease exactly. [Latest reading and history in JSON](latest.json) · [Full index panel](https://taza-ae-dubai-indices.static.hf.space/)

> Pay and budget shares are scenarios. Monthly rents are modelled from broad apartment indices and fixed annual medians. The figures cannot estimate how many households can afford a home.

## Launch analysis · December 2026

## An AED 18,000 salary cleared the rent test by AED 19 a month

In November 2026 a Dubai renter setting aside 30% of an AED 18,000 monthly salary could cover the modelled rent on a new one-bedroom lease for the first time since January. The margin was **AED 227 for the entire year**. In October the same budget fell short by AED 18.

The Taza Dubai Affordability Index reached **100.35 points** in November, up from 98.95 in May. At 100 points, the annual rent budget exactly covers the benchmark. The November result is close enough to that line for a different choice of which flats to count to put the renter back below it.

A more durable finding concerns pay rises. Over the year to November, a **3% raise** would have improved a renter’s ability to cover a new lease by **1.28%**. On a renewal, coverage would still have fallen **1.63%** from a year earlier despite that raise. Those two changes follow directly from rent movements. They hold for any starting salary and any fixed share of it.

The salary and raise are examples. The observed inputs are Dubai rent indices and citywide totals and rent distributions from registered leases. This study uses no payroll data. These figures tell a renter how much pay would keep pace with rent. They cannot tell us how many residents received that much.

## Why did the budget cover rent again in November?

At AED 18,000 a month, the example household earns AED 216,000 a year. It earmarks AED 5,400 a month for rent, or AED 64,800 over a year. We keep both its pay and its choice of 30% fixed, then change the cost of a new lease each month.

![Taza Dubai Affordability Index for a fixed AED 18,000 monthly salary, with 100 marking full coverage of the modelled one-bedroom rent.](chart.svg)

| Month | Modelled rent, AED/year | Monthly pay at 30%, AED | Annual surplus or shortfall, AED | Points |
|---|---:|---:|---:|---:|
| November 2025 | 63,497 | 17,638 | +1,303 | 102.05 |
| January 2026 | 64,450 | 17,903 | +350 | 100.54 |
| February | 64,930 | 18,036 | −130 | 99.80 |
| May | 65,487 | 18,191 | −687 | 98.95 |
| September | 65,069 | 18,075 | −269 | 99.59 |
| October | 64,818 | 18,005 | −18 | 99.97 |
| November | 64,573 | 17,937 | +227 | 100.35 |

The new apartment rent index published by the [Dubai Data and Statistics Establishment (DDSE)](https://data.dubai/o/dda/data-services/dataset-metadata?datasetId=250159075&download=true) fell every month from June through November. Its six declines cut the modelled monthly pay threshold by AED 254. By the end of that run a renter still needed AED 299 more in pay each month than in November 2025. Both comparisons matter to someone negotiating a salary after a year in the same job.

Why pick AED 18,000? It is the nearest thousand to the AED 18,056 monthly pay implied by the observed annual median at a 30% share. We deliberately chose a salary close to the line so that readers can see when a modest rent change affects the answer. From January through November 2026 a salary of AED 17,000 cleared the test in zero months, AED 18,000 in two and AED 19,000 in all eleven. The crossing depends on the chosen pay point.

## Where does the monthly rent come from?

The [Dubai Land Department’s Rent Contracts register](https://dubailand.gov.ae/en/open-data/real-estate-data/) supplies the dirham amounts. Taza’s [annual rent tables](https://github.com/taza-ae/dubai-rent-and-salary/blob/bd36de02a71ef9071b0d245d818328623277f1db/data/by_year.csv) count 99,152 new contracts for single residential one-bedroom flats starting between 1 December 2025 and 30 November 2026. The median annualised amount was **AED 65,000**.

DDSE supplies the timing. Its monthly “Units - New” series covers apartments of different sizes. The index averaged 116.6058 over those twelve months and stood at 115.84 in November. We scale the AED 65,000 median by the ratio of the November reading to that average. That gives **AED 64,573** for the year, or about AED 5,381 per month. Dividing the annual budget by this figure and multiplying by 100 gives the index.

This approach makes a specific assumption. A one-bedroom benchmark moves in step with the broad new apartment index. The monthly estimates do not measure the median of each month’s one-bedroom contracts. The method also uses a full year of information to reconstruct earlier months. The result is a retrospective series. It would have been impossible to quote these exact levels in January 2025.

A check against the [two six-month samples](inputs/sensitivity.csv) shows the distinction. The actual one-bedroom median was AED 65,000 in **both** halves of the calibration year. Our model averaged AED 64,906 in the first half and AED 65,094 in the second. A broad monthly index can move while the middle contract stays at a round number. For the price on a specific lease, the signed amount takes precedence.

## Would a 3% raise keep up?

Suppose two households each receive a 3% pay increase and keep their rent budgets at the same percentage of pay. One is looking for a new apartment. The other is comparing renewal terms. The question is how much each budget buys relative to last year.

![Year-on-year pay changes required to keep coverage constant for new apartment leases and renewals, with a 3% pay rise marked for comparison.](pay.svg)

In January 2026 the new-lease index was 8.95% above January 2025. The renewal index was up 6.40%. By July the two growth rates were almost equal, at 5.87% and 5.90%. In October a 3% rise first overtook annual new-lease growth in the available comparisons. Renewal growth stayed above 3% throughout.

| Example annual pay change | Change in new-lease coverage, November 2026 | Change in renewal coverage, November 2026 |
|---|---:|---:|
| No raise | −1.67% | −4.50% |
| +3% | +1.28% | −1.63% |
| +5% | +3.25% | +0.28% |

For a new lease, divide 1.03 by the ratio of the November 2026 rent index (115.84) to the November 2025 reading (113.91). The answer is 1.0128. For a renewal the corresponding readings are 115.40 and 110.21, giving 0.9837. The annual rent anchors and the initial salary cancel out. The break-even raises were **1.69% on a new lease and 4.71% on a renewal**.

Faster renewal growth can coexist with lower renewal rents. The [renewal sample](inputs/sensitivity.csv) contained 131,438 one-bedroom contracts with a median of AED 53,662 over the calibration year. Moving that amount with the renewal index gives AED 54,570 for November, about AED 10,003 below the modelled new lease. These are different groups of homes and tenants. We cannot infer what a particular tenant would save by staying put.

## Does a steady median mean the cheaper flats stood still?

The registered rents tell a different story at either end of the middle half of the market.

![Annual registered new one-bedroom rents for years ending in November 2024, 2025 and 2026. The median held at AED 65,000 in the last two years while the lower quartile rose and the upper quartile fell.](leases.svg)

Between the years ending November 2025 and November 2026 the lower quartile rose from AED 50,000 to AED 51,500. The upper quartile fell from AED 84,000 to AED 80,000. The distance between the two narrowed by AED 5,500, even as the median held at AED 65,000.

At a 30% rent share, the pay needed to reach the lower quartile rose by about **AED 417 a month**. At the upper quartile it fell by **AED 1,111**. That is a bigger shift than the AED 254 change at the modelled midpoint between May and November. The mix of flats in each annual group can shift. The figures measure where contracts were signed in the distribution. They cannot track repeat rents on the same homes.

This is also a limit of the calculator. It takes the most recent calibration year’s quartiles and moves them with the same monthly index as the median. It can show what a different point in the distribution means for a budget. The historical annual tables remain the source for how the distribution itself changed.

## How much does the choice of flat or rent budget matter?

For November 2026, these are the monthly salaries implied by the modelled new-lease midpoints. The calculator lets you change the month, size, pay and budget share.

| Flat size | Annual rent, AED | Pay at 25%, AED/month | Pay at 30%, AED/month | Pay at 35%, AED/month |
|---|---:|---:|---:|---:|
| Studio | 43,711 | 14,570 | 12,142 | 10,407 |
| One bedroom | 64,573 | 21,524 | 17,937 | 15,375 |
| Two bedrooms | 89,409 | 29,803 | 24,836 | 21,288 |
| Three bedrooms | 147,028 | 49,009 | 40,841 | 35,007 |

Moving from a one-bedroom to a two-bedroom benchmark adds about AED 6,899 to the monthly pay needed at 30%. Raising the rent share from 30% to 35% on an AED 18,000 salary frees another AED 900 a month for rent. Exactly that amount comes out of the budget for other uses. The choice of 30% is a comparison convention. Every household has its own other expenses.

## Would the result survive a different choice of leases?

![The annual rent margin for three alternative one-bedroom samples. The sensitivity check changes the sign of the result.](sample.svg)

Take only contracts with an individual as the tenant. The observed median slips to AED 64,615 and the model gives a November surplus of AED 609. Take flats between the fifth and 95th percentiles of floor area for that size label instead. The median rises to AED 65,500 and the same budget falls short by AED 270. Counting each contract number once leaves the headline unchanged.

The [sample tests](variants.csv) describe alternative definitions, with no probability attached. For someone whose budget is this close to the benchmark, even a small difference in the actual offer matters. A lease at AED 65,000 exceeds the example budget by AED 200 a year. The model’s surplus cannot change the terms of that offer.

The figures cover annualised rent for a whole flat. They leave out deposits, moving costs, utilities, fees and the timing of payments. They say little about rooms, informal sharing or employer accommodation. For a move, compare the annual rent with annual pay, then separately check the cash needed on each payment date. A household can pass the annual test and still lack the cash for the first cheque.

The [monthly series](data.csv), [flat-size scenarios](models.csv), [annual distributions](inputs/annual.csv) and [method and source notes](METHOD.md) allow readers to check each calculation. All sums in the tables are rounded after calculation.

## بالعربية

بلغ مؤشر تازا للقدرة على تحمّل الإيجار في دبي **100.35 نقطة في نوفمبر 2026**. يفترض المؤشر راتباً شهرياً قدره 18,000 درهم وتخصيص 30٪ منه للإيجار. وتعني 100 نقطة أن الميزانية تغطي الإيجار السنوي المقدّر بالكامل. في نوفمبر بلغ الإيجار السنوي المقدّر لشقة بغرفة نوم واحدة بعقد جديد 64,573 درهماً، أي أقل من الميزانية بنحو 227 درهماً فقط في السنة.

استند الحساب إلى وسيط الإيجار السنوي في 99,152 عقداً جديداً وإلى التغيّر الشهري في مؤشر إيجارات الشقق بدبي. الراتب المفترض مثال حسابي، ولا تقيس الدراسة رواتب السكان الفعلية أو نسبة الأسر القادرة على الاستئجار. ويتغيّر الاستنتاج باختلاف العينة. فعند الاقتصار على الشقق الواقعة ضمن النطاق الأوسط الذي يشمل 90٪ من المساحات، يظهر عجز سنوي قدره 270 درهماً.

للحفاظ على نسبة الإيجار نفسها من الراتب مقارنةً بنوفمبر 2025، كان يلزم ارتفاع الراتب بنسبة **1.69٪ للعقود الجديدة و4.71٪ للعقود المجدّدة**. ولا تشمل الحسابات التأمين أو الفواتير أو تكاليف الانتقال.

## What is in this release

How far would a salary stretch on a new lease or a renewal? [Open the tool](https://taza-ae-dubai-indices.static.hf.space/dubai-affordability-index/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-indices.static.hf.space/dubai-affordability-index/dubai-affordability-index.zip) includes an offline copy in `explore.html`.

**Main table · 23 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [models.csv](models.csv) · 92 rows
- [variants.csv](variants.csv) · 138 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Updates and release policy

Taza checks for new observations each month. `latest_period` is the latest observation accepted for this series. A new check alone does not change that date. The feature above preserves the context of the first edition. For the current reading use [latest.json](latest.json) or the [live feed](https://taza-ae-dubai-indices.static.hf.space/dubai-affordability-index/latest.json). The series may lag the calendar when a source is delayed.

Run `python3 refresh.py` in a **separate working copy** for a source check and local rebuild. This command can update the working data files. The downloaded release remains a fixed, citable edition. Compare the result against the previous tables and review revisions before using a new observation.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Leases](leases.svg) · [Pay](pay.svg) · [Sample](sample.svg) · [Trend](trend.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="Taza Dubai Affordability Index" src="https://taza.ae/research/desk/dubai-affordability-index/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-affordability-index/">Taza Research (taza.ae)</a> · Taza Dubai Affordability Index<br>Data from Dubai Data and Statistics Establishment and Dubai Land Department (Ejari), analysed by Taza.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-affordability-index/), “Taza Dubai Affordability Index” v1.0.0. Data from Dubai Data and Statistics Establishment and Dubai Land Department (Ejari), analysed by Taza. https://doi.org/10.5281/zenodo.25676968

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [Taza True Cost of Living Index](https://github.com/taza-ae/dubai-cost-of-living-index)
- [Taza Rental Pressure Index](https://github.com/taza-ae/dubai-rental-pressure-index)
- [How much does an extra bedroom cost in Dubai?](https://github.com/taza-ae/dubai-bedroom-rent-gap)
- [Dubai monthly rent payments. What does zero interest cost?](https://github.com/taza-ae/dubai-monthly-rent-payments)
- [When Dubai can call eleven cities](https://github.com/taza-ae/dubai-workday-overlap)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
