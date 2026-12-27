# Taza Dubai Affordability Index

Divide 30% of AED 18,000 × 12 by a one-bedroom rent benchmark and multiply by 100. The AED 65,000 anchor moves with the DDSE new-unit rent index relative to its December 2025 to November 2026 mean.

### Main table · 23 rows

Field | Type | Definition
---|---|---
| `month` | string | Dubai calendar month, YYYY-MM |
| `affordability_index` | number | Points, 100 when 30% of AED 18,000 monthly pay covers modelled new one-bedroom rent exactly |
| `ddse_new` | number | DDSE Units - New index, 2024 = 100 |
| `ddse_renew` | number | DDSE Units - Renew index, 2024 = 100 |
| `new_aed_year` | number | Modelled annual rent for a new one-bedroom lease, AED |
| `renew_aed_year` | number | Modelled annual rent for a renewed one-bedroom lease, AED |
| `pay_30_aed_month` | number | Monthly pay at 30% for a new one-bedroom lease, AED |
| `renew_pay_30_aed_month` | number | Monthly pay at 30% for a renewed one-bedroom lease, AED |
| `new_share_pct` | number | Modelled new one-bedroom rent as a percentage of AED 18,000 monthly pay |
| `margin_aed_year` | number | AED 64,800 annual budget less modelled new one-bedroom rent, AED |
| `new_keep_up_pct` | number | Annual pay change to hold new-lease coverage constant, percent |
| `renew_keep_up_pct` | number | Annual pay change to hold renewal coverage constant, percent |
| `coverage_change_3_new_pct` | number | Relative change in new-lease coverage after a 3% pay rise over 12 months, percent |
| `coverage_change_3_renew_pct` | number | Relative change in renewal coverage after a 3% pay rise over 12 months, percent |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
