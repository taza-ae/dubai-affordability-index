"""Taza Dubai Affordability Index. All calculations run offline."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from statistics import mean
import sys
import tempfile

sys.dont_write_bytecode = True

MONTHS = 'January February March April May June July August September October November December'.split()
MONTHS_AR = 'يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()
FIELDS = ['month','general','units','units_new','units_renew','villas','villas_new','villas_renew']
SIZES = {'studio':'Studio', '1br':'One bedroom', '2br':'Two bedrooms', '3br':'Three bedrooms'}
PAY = 18000
BUDGET = 12 * PAY * .3
ANCHORS = {
    'annual.csv':'6e5a3f3f2d38847341f6512c6b7babee2ff11a1f84bb942a034f9d04d2ca8fe7',
    'sensitivity.csv':'cdee13adae086d12328e1ef031df91734900e652ebba0ea2997b7673fda428b3'
}
DICTIONARY = {
    'month':'Dubai calendar month, YYYY-MM',
    'affordability_index':'Points, 100 when 30% of AED 18,000 monthly pay covers modelled new one-bedroom rent exactly',
    'ddse_new':'DDSE Units - New index, 2024 = 100',
    'ddse_renew':'DDSE Units - Renew index, 2024 = 100',
    'new_aed_year':'Modelled annual rent for a new one-bedroom lease, AED',
    'renew_aed_year':'Modelled annual rent for a renewed one-bedroom lease, AED',
    'pay_30_aed_month':'Monthly pay at 30% for a new one-bedroom lease, AED',
    'renew_pay_30_aed_month':'Monthly pay at 30% for a renewed one-bedroom lease, AED',
    'new_share_pct':'Modelled new one-bedroom rent as a percentage of AED 18,000 monthly pay',
    'margin_aed_year':'AED 64,800 annual budget less modelled new one-bedroom rent, AED',
    'new_keep_up_pct':'Annual pay change to hold new-lease coverage constant, percent',
    'renew_keep_up_pct':'Annual pay change to hold renewal coverage constant, percent',
    'coverage_change_3_new_pct':'Relative change in new-lease coverage after a 3% pay rise over 12 months, percent',
    'coverage_change_3_renew_pct':'Relative change in renewal coverage after a 3% pay rise over 12 months, percent'
}


def csv_text(rows):
    text = io.StringIO()
    w = csv.DictWriter(text, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return text.getvalue()


def dumps(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n'


def observations(text):
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames != FIELDS:
        raise ValueError('unexpected DDSE columns')
    rows = []
    for i, row in enumerate(reader):
        month = row['month']
        if len(row) != len(FIELDS) or month != f'{2025 + i // 12}-{i % 12 + 1:02}':
            raise ValueError('DDSE series must start in Jan 2025 and be contiguous')
        for field in FIELDS[1:]:
            x = row[field] = float(row[field])
            if not 50 <= x <= 300 or (rows and abs(x/rows[-1][field]-1) > .10):
                raise ValueError(f'{month} {field} outside review bounds')
        for mix, a, b in [('general','units','villas'), ('units','units_new','units_renew'),
                          ('villas','villas_new','villas_renew')]:
            if not min(row[a],row[b])-.02 <= row[mix] <= max(row[a],row[b])+.02:
                raise ValueError(f'{month} {mix} outside component range')
        rows.append(row)
    if not rows:
        raise ValueError('empty DDSE input')
    return rows


def fixed(root, name):
    text = (root/'inputs'/name).read_bytes().replace(b'\r\n',b'\n')
    if hashlib.sha256(text).hexdigest() != ANCHORS[name]:
        raise ValueError('changed fixed calibration input ' + name)
    return list(csv.DictReader(io.StringIO(text.decode('utf-8'))))


def calculate(rows, annual, variants):
    base = [r for r in rows if '2025-12' <= r['month'] <= '2026-11']
    if len(base)!=12:
        raise ValueError('DDSE missing part of the fixed calibration period')
    means = {k: mean(r[k] for r in base) for k in ('units_new','units_renew')}
    med = {r['size']: r for r in annual if r['period_end']=='2026-11-30'}
    renew = {r['size']: int(r['median_aed_year']) for r in variants if r['variant']=='renewals_only'}
    data, models, sensitivity = [], [], []
    for i, r in enumerate(rows):
        a, b = (r[k]/means[k] for k in ('units_new','units_renew'))
        for size in SIZES:
            lo, mid, hi = [int(med[size][k])*a for k in ('p25_aed_year','median_aed_year','p75_aed_year')]
            renewal = renew[size]*b
            models.append(dict(month=r['month'], size=size, new_p25=round(lo,6), new_mid=round(mid,6),
                               new_p75=round(hi,6), renew_mid=round(renewal,6)))
            if size!='1br':
                continue
            item = dict(month=r['month'], affordability_index=round(100*BUDGET/mid,2),
                        ddse_new=r['units_new'], ddse_renew=r['units_renew'], new_aed_year=round(mid,2),
                        renew_aed_year=round(renewal,2), pay_30_aed_month=round(mid/3.6,2),
                        renew_pay_30_aed_month=round(renewal/3.6,2), new_share_pct=round(mid/(12*PAY)*100,4),
                        margin_aed_year=round(BUDGET-mid,2))
            for kind in ('new','renew'):
                key = 'units_' + kind
                ratio = r[key]/rows[i-12][key] if i>=12 else None
                item[kind+'_keep_up_pct'] = round(100*(ratio-1),4) if ratio else None
                item['coverage_change_3_'+kind+'_pct'] = round(100*(1.03/ratio-1),4) if ratio else None
            data.append({k:item[k] for k in DICTIONARY})
        for z in variants:
            if z['size']=='1br' and z['kind']=='reasonable':
                anchor = int(z['median_aed_year'])
                sensitivity.append(dict(month=r['month'],variant=z['variant'],contracts=int(z['contracts']),
                                        anchor_aed_year=anchor, model_aed_year=round(anchor*a,2),
                                        margin_aed_year=round(BUDGET-anchor*a,2),
                                        index_points=round(100*BUDGET/(anchor*a),2)))
    return data, models, sensitivity


def metadata(data):
    last = data[-1]
    period = last['month']
    month = int(period[5:])-1
    english = MONTHS[month] + ' ' + period[:4]
    arabic = MONTHS_AR[month] + ' ' + period[:4]
    points = last['affordability_index']
    pay = last['pay_30_aed_month']
    new = last['new_keep_up_pct']
    renew = last['renew_keep_up_pct']
    result = dict(
        key='afford',
        title='Taza Dubai Affordability Index',
        period=f"January 2025 to {english}",
        latest_period=period, latest_value=points, unit='index points', frequency='monthly',
        signal='One-bedroom rent covered by a fixed budget',
        base='100 = AED 64,800 covers the modelled annual rent on a new one-bedroom lease exactly',
        summary=(f'In {english}, the Taza Dubai Affordability Index stood at {points:.2f} points. '
                 f'To spend 30% of pay on the modelled new one-bedroom lease, a renter would need AED {pay:,.0f} '
                 'a month against the index’s AED 18,000 salary assumption.'),
        context=(f'In {english}, keeping rent at the previous year’s share of pay took '
                 f'a pay change of {new:+.2f}% for new leases and {renew:+.2f}% for renewals.'),
        limitations=('Pay and budget shares are scenarios. Monthly rents are modelled from broad apartment '
                     'indices and fixed annual medians. The figures cannot estimate how many households can afford a home.'),
        method=('Divide 30% of AED 18,000 × 12 by a one-bedroom rent benchmark and multiply by 100. '
                'The AED 65,000 anchor moves with the DDSE new-unit rent index relative to its '
                'December 2025 to November 2026 mean.'),
        provider='Dubai Data and Statistics Establishment and Dubai Land Department (Ejari), analysed by Taza',
        summary_ar=(f'بلغ مؤشر تازا للقدرة على تحمّل الإيجار في دبي {points:.2f} نقطة في {arabic}، '
                    f'وبلغ الراتب الشهري اللازم وفق النموذج {pay:,.0f} درهماً لتخصيص 30٪ منه لإيجار شقة بغرفة نوم واحدة بعقد جديد.'),
        license='Dubai Open Data Licence',
        terms=('The [Dubai Data and Statistics Establishment](https://data.dubai/o/dda/data-services/dataset-metadata?datasetId=250159075&download=true) '
               'publishes the Residential Rent Price Index from Ejari. The Dubai Land Department publishes '
               '[Rent Contracts](https://data.dubai/). [Taza](https://taza.ae/) used both to model rent coverage. '
               'The DDSE extract and adapted tables are shared under the Dubai Open Data Licence. '
               'The original [Taza annual tables](https://github.com/taza-ae/dubai-rent-and-salary) carry '
               '[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) with the underlying Dubai open data terms. '
               'Credit both publishers and Taza, identify adaptations and retain the applicable terms. '
               'The index is independent and carries no government endorsement.'),
        question='How far would a salary stretch on a new lease or a renewal?',
        category='Rental affordability',
        hero=['Dubai affordability','How far does a fixed salary stretch?', f'{points:.2f}', f'{pay:,.0f}',
              'Coverage points','AED pay / month','One bedroom · new lease · 30% of pay',
              f'DDSE and DLD · {period} · modelled rent'],
        dictionary=DICTIONARY, keywords=['Dubai rent','affordability index','salary','Ejari','lease renewal','housing costs'],
        trend=[[r['month'],r['affordability_index']] for r in data])
    if any(len(s)>n for s,n in zip(result['hero'], [24,41,8,8,22,22,43,58])):
        raise ValueError('cover labels too long')
    return result


def generate(root, snapshot):
    import charts
    rows = observations(snapshot)
    annual = fixed(root,'annual.csv')
    data, models, tests = calculate(rows,annual,fixed(root,'sensitivity.csv'))
    periods = [x['month'] for x in reversed(data)]
    controls = [['period','Month',periods,periods[0]],
                ['home','Flat size',list(SIZES.items()),'1br'],
                ['salary','Example monthly pay · AED',dict(min=100,max=1000000,step=1),PAY],
                ['share','Rent budget · % of pay',dict(min=1,max=100,step=.5),30]]
    return {'data.csv':csv_text(data), 'records.json':dumps(data), 'models.csv':csv_text(models),
            'interactive.json':dumps(models), 'variants.csv':csv_text(tests), 'meta.json':dumps(metadata(data)),
            'controls.json':dumps(controls), **charts.render(data,tests,annual)}


def write(root, files, check):
    changed = {name:text for name,text in files.items()
               if not (root/name).exists() or (root/name).read_text(encoding='utf-8')!=text}
    if check and changed:
        raise ValueError('rebuild required for ' + ', '.join(changed))
    if changed:
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            for name, text in changed.items():
                staged = Path(tmp)/name
                staged.parent.mkdir(exist_ok=True)
                staged.write_bytes(text.encode('utf-8'))
            for name in changed:
                (Path(tmp)/name).replace(root/name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    outputs = generate(root,(root/'inputs/ddse.csv').read_text(encoding='utf-8'))
    write(root, outputs, args.check)
    print('Affordability outputs verified' if args.check else 'Affordability outputs built')
