"""Independent offline audit of the Taza Dubai Affordability Index."""
import csv
import json
from decimal import Decimal as D
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent


def table(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def load(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))


def near(value, expected, places=2):
    delta = abs(D(str(value)) - expected)
    if delta > D('0.500001') * D(10) ** -places:
        raise ValueError(f'Expected {expected}, got {value}')


def check():
    source = table('inputs/ddse.csv')
    observed = table('inputs/annual.csv')
    samples = table('inputs/sensitivity.csv')
    months = [r['month'] for r in source]
    main = table('data.csv')
    models = table('models.csv')
    tests = table('variants.csv')
    assert len(months) >= 23 and len(main) == len(months)
    assert len(models)==4*len(months) and len(tests)==6*len(months)
    for rows, filename in ((main,'records.json'),(models,'interactive.json')):
        records = load(filename)
        assert len(rows)==len(records)
        for row, record in zip(rows, records):
            expected = {k:(v if k in ('month','size') else float(v) if v else None) for k,v in row.items()}
            assert expected == record
    meta = load('meta.json')
    assert meta['latest_period']==months[-1] and meta['latest_value']==float(main[-1]['affordability_index'])
    assert meta['trend']==[[r['month'],float(r['affordability_index'])] for r in main]
    assert set(meta['dictionary'])==set(main[0])
    controls = load('controls.json')
    assert controls[0][2]==months[::-1] and controls[0][3]==months[-1]
    reference = {r['size']:r for r in observed if r['period_start']=='2025-12-01'}
    renew = {r['size']:r for r in samples if r['variant']=='renewals_only'}
    variants = {r['variant']:r for r in samples if r['kind']=='reasonable' and r['size']=='1br'}
    assert sum(int(r['contracts']) for r in reference.values())==223035
    assert int(reference['1br']['contracts'])==99152 and int(renew['1br']['contracts'])==131438
    assert int(reference['1br']['median_aed_year'])==65000 and int(renew['1br']['median_aed_year'])==53662
    assert {r['median_aed_year'] for r in samples if r['size']=='1br' and r['kind']=='period'}=={'65000'}
    assert months[11]=='2025-12' and months[22]=='2026-11'
    totals = {k:sum(D(r['units_'+k]) for r in source[11:23]) for k in ('new','renew')}
    for i,r in enumerate(main):
        m = months[i]
        assert m==r['month']==f'{2025+i//12}-{i%12+1:02}'
        for k in ('new','renew'):
            ix = D(source[i]['units_'+k])
            assert ix==D(r['ddse_'+k])
            if i<12:
                assert not r[k+'_keep_up_pct'] and not r['coverage_change_3_'+k+'_pct']
            else:
                previous = D(source[i-12]['units_'+k])
                near(r[k+'_keep_up_pct'], (ix-previous)*100/previous,4)
                near(r['coverage_change_3_'+k+'_pct'], (previous*103-ix*100)/ix,4)
        n = D(source[i]['units_new'])*12/totals['new']
        b = D(source[i]['units_renew'])*12/totals['renew']
        rent, extension = 65000*n,53662*b
        near(r['new_aed_year'],rent)
        near(r['renew_aed_year'],extension)
        near(r['affordability_index'],D(6480000)/rent)
        near(r['margin_aed_year'],64800-rent)
        near(r['new_share_pct'],rent/2160,4)
        near(r['pay_30_aed_month'],rent*10/36)
        near(r['renew_pay_30_aed_month'],extension*10/36)
        home_rows = models[i*4:i*4+4]
        assert {z['size'] for z in home_rows}==set(reference)
        for z in home_rows:
            assert z['month']==m
            for k,t in (('new_p25','p25'),('new_mid','median'),('new_p75','p75')):
                near(z[k],D(reference[z['size']][t+'_aed_year'])*n,6)
            near(z['renew_mid'],D(renew[z['size']]['median_aed_year'])*b,6)
        checks = tests[i*6:i*6+6]
        assert {z['variant'] for z in checks}==set(variants)
        for z in checks:
            sample = variants[z['variant']]
            assert z['month']==m and z['contracts']==sample['contracts']
            assert z['anchor_aed_year']==sample['median_aed_year']
            cost = D(sample['median_aed_year'])*n
            near(z['model_aed_year'],cost)
            near(z['margin_aed_year'],64800-cost)
            near(z['index_points'],D(6480000)/cost)
    for file in ['chart.svg','pay.svg','leases.svg','sample.svg']:
        assert 'Taza · taza.ae' in ''.join(ET.parse(ROOT/file).getroot().itertext())
    print(f'Checked {len(months)} months, {len(models)} size scenarios and {len(tests)} sample tests')


if __name__=='__main__':
    check()
