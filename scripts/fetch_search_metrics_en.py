#!/usr/bin/env python3
"""fetch_search_metrics_en.py — pull real GSC + Bing metrics into data/metrics/.

Setup (one time):
  • .env (gitignored) needs GSC_OAUTH_CLIENT_JSON_PATH and GSC_PROPERTY,
    plus BING_API_KEY / BING_SITE_URL.
  • First run opens a browser for Google OAuth consent; the resulting token
    is saved outside the repo (C:/Users/27040/.secrets/gsc-oauth-token.json).

Usage:
  python scripts/fetch_search_metrics_en.py [--days 28] [--no-bing]

No secrets are printed. Output: data/metrics/search_<YYYY-MM-DD_HHMM>.json
"""
import argparse
import json
import os
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent.parent / '.env')
except ImportError:
    pass

BASE = Path(__file__).resolve().parent.parent
OUT_DIR = BASE / 'data' / 'metrics'
SCOPES = ['https://www.googleapis.com/auth/webmasters.readonly']
DEFAULT_TOKEN = Path(r'C:\Users\27040\.secrets\gsc-oauth-token.json')


def _creds():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    token_path = Path(os.getenv('GSC_OAUTH_TOKEN_PATH') or str(DEFAULT_TOKEN))
    client_path = os.getenv('GSC_OAUTH_CLIENT_JSON_PATH', '')
    if not client_path or not Path(client_path).is_file():
        raise RuntimeError('GSC_OAUTH_CLIENT_JSON_PATH missing or file not found')

    creds = None
    if token_path.is_file():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if creds and creds.valid:
        return creds
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        flow = InstalledAppFlow.from_client_secrets_file(client_path, SCOPES)
        creds = flow.run_local_server(port=0, prompt='select_account')
    token_path.parent.mkdir(parents=True, exist_ok=True)
    token_path.write_text(creds.to_json(), encoding='utf-8')
    try:
        os.chmod(token_path, 0o600)
    except OSError:
        pass
    return creds


def _gsc_property() -> str:
    prop = os.getenv('GSC_PROPERTY', '').strip()
    if not prop:
        raise RuntimeError('GSC_PROPERTY missing in .env')
    return prop


def _fetch_gsc(days: int) -> dict:
    from googleapiclient.discovery import build

    service = build('searchconsole', 'v1', credentials=_creds(), cache_discovery=False)
    prop = _gsc_property()
    end = date.today() - timedelta(days=2)   # GSC has ~2 day reporting lag
    start = end - timedelta(days=days - 1)
    body = {
        'startDate': start.isoformat(),
        'endDate': end.isoformat(),
        'dimensions': ['date'],
        'type': 'web',
        'rowLimit': 1000,
    }
    daily = service.searchanalytics().query(siteUrl=prop, body=body).execute()

    by_query = service.searchanalytics().query(siteUrl=prop, body={
        **body, 'dimensions': ['query'], 'rowLimit': 50,
    }).execute()
    by_page = service.searchanalytics().query(siteUrl=prop, body={
        **body, 'dimensions': ['page'], 'rowLimit': 50,
    }).execute()

    def _rows(resp):
        out = []
        for r in resp.get('rows', []):
            out.append({
                'keys': r.get('keys', []),
                'clicks': r.get('clicks', 0),
                'impressions': r.get('impressions', 0),
                'ctr': round(r.get('ctr', 0), 4),
                'position': round(r.get('position', 0), 2),
            })
        return out

    rows = _rows(daily)
    return {
        'property': prop,
        'start_date': start.isoformat(),
        'end_date': end.isoformat(),
        'totals': {
            'clicks': sum(r['clicks'] for r in rows),
            'impressions': sum(r['impressions'] for r in rows),
        },
        'daily': rows,
        'top_queries': _rows(by_query),
        'top_pages': _rows(by_page),
    }


def _fetch_bing() -> dict:
    import requests
    key = os.getenv('BING_API_KEY', '').strip()
    site = os.getenv('BING_SITE_URL', '').strip()
    if not key or not site:
        return {'configured': False, 'note': 'BING_API_KEY or BING_SITE_URL missing'}
    base = 'https://ssl.bing.com/webmaster/api.svc/json'
    out = {'configured': True, 'site': site}
    for method, params in (
        ('GetUserSites', {}),
        ('GetRankAndTrafficStats', {'siteUrl': site}),
        ('GetPageStats', {'siteUrl': site}),
        ('GetQueryStats', {'siteUrl': site}),
    ):
        try:
            r = requests.get(f'{base}/{method}', params={'apikey': key, **params}, timeout=25)
            r.raise_for_status()
            data = r.json()
            payload = data.get('d', data)
            if method == 'GetUserSites':
                out['verified_sites'] = [
                    {'url': x.get('Url'), 'verified': bool(x.get('IsVerified'))}
                    for x in (payload or []) if isinstance(x, dict)
                ]
            elif isinstance(payload, list):
                out[method] = {'rows': len(payload), 'data': payload}
            else:
                out[method] = payload
        except Exception as e:
            out[method + '_error'] = f'{type(e).__name__}: {e}'
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--days', type=int, default=28)
    ap.add_argument('--no-bing', action='store_true')
    args = ap.parse_args()

    result = {
        'generated_at': datetime.now().isoformat(timespec='seconds'),
        'gsc': _fetch_gsc(args.days),
        'bing': {} if args.no_bing else _fetch_bing(),
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"search_{datetime.now().strftime('%Y-%m-%d_%H%M')}.json"
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    g = result['gsc']
    print(f"[GSC] {g['property']} {g['start_date']}..{g['end_date']} "
          f"clicks={g['totals']['clicks']} impressions={g['totals']['impressions']} "
          f"rows={len(g['daily'])}")
    print(f"[BING] {json.dumps(result['bing'], ensure_ascii=False)[:400]}")
    print(f'[SAVED] {path.relative_to(BASE)}')


if __name__ == '__main__':
    main()
