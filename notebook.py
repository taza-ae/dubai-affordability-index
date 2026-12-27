"""A pay rise can change rent coverage in opposite directions."""
import csv

with open('data.csv', encoding='utf-8') as source:
    observations = {r['month']: r for r in csv.DictReader(source)}

# Hold the fraction of pay assigned to rent constant.
before, after = observations['2025-11'], observations['2026-11']
for kind in ['new', 'renew']:
    ratio = float(after['ddse_'+kind]) / float(before['ddse_'+kind])
    coverage_change = (1.03 / ratio - 1) * 100
    print(f'{kind:5}   matching raise {(ratio-1)*100:.2f}%   coverage after 3% raise {coverage_change:+.2f}%')
    assert abs(coverage_change - float(after['coverage_change_3_'+kind+'_pct'])) < 0.000051

# Which months cover a new one-bedroom lease at the example salary?
within = [month for month, row in observations.items()
          if '2026-01' <= month <= '2026-11' and float(row['new_aed_year']) <= 18000 * 12 * .30]
print('Months within the budget in January to November 2026', within)
# Recompute the same test from the published rent index and the fixed annual anchor.
baseline = sum(float(r['ddse_new']) for m,r in observations.items()
               if '2025-12' <= m <= '2026-11') / 12
limit = baseline * 64800 / 65000
assert within == [m for m,r in observations.items()
                  if '2026-01' <= m <= '2026-11' and float(r['ddse_new']) <= limit]
