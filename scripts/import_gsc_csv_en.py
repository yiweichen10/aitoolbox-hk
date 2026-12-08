#!/usr/bin/env python3
"""Parse Google Search Console CSV / ZIP exports into a normalized metrics JSON.

Why: the GSC API is blocked by an OAuth test-user grant on this account
(2026-12-08). Until that is resolved, the export/import path keeps the
measurement loop alive without any manual copy/paste.

Usage:
  python scripts/import_gsc_csv_en.py path/to/export.zip
  python scripts/import_gsc_csv_en.py path/to/queries.csv --out data/metrics/gsc_latest.json

GSC CSVs have 2 metadata lines before the real header; this script finds the
header row by looking for Clicks + Impressions, and handles ZIP members with
localized names (e.g. 查询.csv / 网页.csv / 日期.csv).
"""
import argparse
import csv
import io
import json
import re
import zipfile
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def _num(v):
    if v is None:
        return 0
    s = str(v).strip().replace(',', '')
    if not s or s in ('-', '—'):
        return 0
    try:
        return float(s) if '.' in s else int(s)
    except ValueError:
        return 0


def _pct(v):
    s = str(v or '').strip().replace('%', '')
    n = _num(s)
    return round(n / 100, 4) if '%' in str(v) else round(n, 4)


def parse_csv(text: str) -> dict:
    lines = text.splitlines()
    header_idx = None
    for i, line in enumerate(lines[:20]):
        low = line.lower()
        if 'clicks' in low and 'impressions' in low:
            header_idx = i
            break
    if header_idx is None:
        return {}
    reader = csv.DictReader(io.StringIO('\n'.join(lines[header_idx:])))
    if not reader.fieldnames:
        return {}
    fields = {f.lower().strip(): f for f in reader.fieldnames}
    def col(*names):
        for n in names:
            if n in fields:
                return fields[n]
        return None
    c_key = col('query', 'page', 'date', 'top queries', 'top pages', 'top dates',
                'queries', 'pages', 'dates', '网址', '查询', '网页', '日期')
    c_clicks = col('clicks', '点击次数')
    c_impr = col('impressions', '展示次数', '展现次数')
    c_ctr = col('ctr', '点击率')
    c_pos = col('position', '平均排名', '排名')
    if not (c_key and c_clicks and c_impr):
        return {}
    label = c_key.lower()
    rows = []
    for r in reader:
        k = (r.get(c_key) or '').strip()
        if not k or k.startswith('#'):
            continue
        rows.append({
            'key': k,
            'clicks': _num(r.get(c_clicks)),
            'impressions': _num(r.get(c_impr)),
            'ctr': _pct(r.get(c_ctr)) if c_ctr else 0,
            'position': round(_num(r.get(c_pos)), 2) if c_pos else 0,
        })
    return {'label': label, 'rows': rows}


def parse_file(path: Path) -> dict:
    out = {}
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if not name.lower().endswith('.csv'):
                    continue
                raw = z.read(name)
                text = raw.decode('utf-8-sig', errors='replace')
                parsed = parse_csv(text)
                if parsed:
                    out[name] = parsed
    else:
        text = path.read_text(encoding='utf-8-sig', errors='replace')
        parsed = parse_csv(text)
        if parsed:
            out[path.name] = parsed
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input', help='GSC export .csv or .zip')
    ap.add_argument('--out', default='', help='output JSON path (default: auto)')
    args = ap.parse_args()

    src = Path(args.input)
    if not src.is_file():
        raise SystemExit(f'File not found: {src}')
    sections = parse_file(src)
    if not sections:
        raise SystemExit('No parseable GSC CSV found (expected Clicks + Impressions header)')

    result = {
        'source': f'GSC CSV export: {src.name}',
        'imported_at': datetime.now().isoformat(timespec='seconds'),
        'sections': sections,
    }
    out = Path(args.out) if args.out else BASE / 'data' / 'metrics' / f"gsc_import_{datetime.now():%Y-%m-%d_%H%M}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    for name, s in sections.items():
        rows = s['rows']
        print(f"[GSC CSV] {name}: {len(rows)} rows, "
              f"clicks={sum(r['clicks'] for r in rows)}, "
              f"impressions={sum(r['impressions'] for r in rows)}")
    print(f'[SAVED] {out}')


if __name__ == '__main__':
    main()
