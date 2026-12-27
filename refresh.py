"""Fetch one complete monthly DDSE snapshot and rebuild the affordability index."""
import datetime as dt
import json
from pathlib import Path
import sys
import time
from urllib.request import Request, urlopen

sys.dont_write_bytecode = True
import build

URL = 'https://data.dubai/o/dda/data-services/dataset-metadata?datasetId=250159075&download=true'
TYPES = {
    'RRPI General Index': ('general', 100),
    'Units': ('units', 76.51),
    'Units - New': ('units_new', 30.34),
    'Units - Renew': ('units_renew', 46.17),
    'Villas': ('villas', 23.49),
    'Villas - New': ('villas_new', 9.49),
    'Villas - Renew': ('villas_renew', 14)
}
DUBAI = dt.timezone(dt.timedelta(hours=4))


def download():
    req = Request(URL, headers={'Accept': 'application/json',
                                'User-Agent': 'Taza-Dubai-Affordability-Index/1.0 (+https://taza.ae/)'})
    for attempt in range(3):
        try:
            with urlopen(req, timeout=35) as response:
                return json.loads(response.read(2_000_000))
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def parse(payload, today):
    if payload.get('success') is not True or not isinstance(payload['data'], list):
        raise ValueError('DDSE did not return a statistics table')
    groups = {}
    for row in payload['data']:
        year, month = row['Year'], row['Month_Number']
        if type(year) is not int or type(month) is not int:
            raise ValueError('period schema changed')
        first = dt.date(year, month, 1)
        if first >= today.replace(day=1):
            raise ValueError('DDSE contains an open or future month')
        period = first.strftime('%Y-%m')
        field, weight = TYPES[row['Type']]
        value = row['Value']
        if (row['Month'] != build.MONTHS[month-1] or row['Quarter_Number'] != (month + 2) // 3
                or float(row['Weight']) != weight or type(value) not in (int, float)
                or not 50 <= value <= 300):
            raise ValueError(f'{period} {field} failed period, weight or value check')
        cells = groups.setdefault(period, {'month': period})
        if field in cells:
            raise ValueError(f'{period} {field} repeated')
        cells[field] = float(value)
    rows = [groups[month] for month in sorted(groups)]
    if not rows or any(set(r) != set(build.FIELDS) for r in rows):
        raise ValueError('incomplete DDSE month')
    return build.csv_text([{k: row[k] for k in build.FIELDS} for row in rows])


def main():
    root = Path(__file__).resolve().parent
    source = root / 'inputs/ddse.csv'
    previous = build.observations(source.read_text(encoding='utf-8'))
    incoming = parse(download(), dt.datetime.now(DUBAI).date())
    rows = build.observations(incoming)
    if len(rows) < len(previous):
        raise ValueError('source lost previously published months')
    revisions = 0
    for before, after in zip(previous, rows):
        for k in build.FIELDS[1:]:
            if abs(after[k] / before[k] - 1) > .05:
                raise ValueError(f"large revision in {before['month']} {k}, review required")
            revisions += before[k] != after[k]
    # Validate and render entirely in memory before changing any files.
    outputs = build.generate(root, incoming)
    outputs['inputs/ddse.csv'] = incoming
    build.write(root, outputs, False)
    added = len(rows)-len(previous)
    print(f"DDSE through {rows[-1]['month']} · {added} new month{'s' if added != 1 else ''} · "
          f"{revisions} revised cell{'s' if revisions != 1 else ''} · {json.loads(outputs['meta.json'])['latest_value']:.2f} points")


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        sys.exit('Affordability refresh stopped · ' + ' '.join(str(exc).split())[:180])
