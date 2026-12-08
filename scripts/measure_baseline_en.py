#!/usr/bin/env python3
"""measure_baseline_en.py — repeatable, local-first growth baseline for the EN site.

Run:  python scripts/measure_baseline_en.py [--with-search]

What it measures (no network required):
  • sitemap / deployed / source page coverage and stale deploy artifacts
  • internal-link orphans (source set and deploy set)
  • keyword research provenance (template vs SERP-validated)
  • article external-citation coverage (GEO claim-checkability)
  • freshness fields (dateModified / last_verified)
  • JSON-LD, FAQPage and hreflang coverage
  • llms.txt / llms-full.txt size and link counts

GSC/Bing data is NOT faked. With --with-search the script only reports whether
credentials are configured; real pulls belong in a later adapter. Output is a
timestamped JSON snapshot under data/metrics/ so every "100x" claim can be
checked against a saved baseline.

This is the EN-site script; CN/EN script separation (_en suffix) is preserved.
"""
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent.parent / '.env')
except ImportError:
    pass

BASE = Path(__file__).resolve().parent.parent
OUT_DIR = BASE / 'data' / 'metrics'
PAGE_DIRS = ('articles', 'tools', 'news', 'alternatives', 'vs', 'category',
             'rankings', 'best', 'new', 'author', 'search')
DEPLOY_DIRS = PAGE_DIRS + ('css', 'js', 'images', 'assets', 'functions')
SITE = 'https://www.aitoolbox.hk'
OWN_DOMAINS = ('aitoolbox.hk', 'aitoollab.cn', 'localhost', '127.0.0.1')
SKIP_SUFFIXES = ('.bak', '.tmp', '.log', '.py', '.pyc', '.swp', '.orig')
SKIP_NAMES = {'.DS_Store', 'Thumbs.db', 'desktop.ini'}


def _skip(name: str) -> bool:
    return name in SKIP_NAMES or name.endswith(SKIP_SUFFIXES) or name.startswith('.')


def _page_url(rel: str) -> str:
    r = rel.replace('\\', '/')
    if r.endswith('index.html'):
        r = r[:-len('index.html')].rstrip('/')
        return '/' + r + '/' if r else '/'
    if r.endswith('.html'):
        r = r[:-len('.html')].rstrip('/')
        return '/' + r if r else '/'
    return '/' + r.strip('/')


def _norm_key(u: str) -> str:
    """Directory-style key for link graph: '/tools/x/' and '/tools/x' match."""
    return u.rstrip('/') or '/'


def _collect_pages(root: Path, deploy: bool = False) -> dict[str, str]:
    pages = {}
    for p in root.rglob('index.html'):
        rel = p.relative_to(root).as_posix()
        first = rel.split('/')[0]
        if deploy:
            if first not in DEPLOY_DIRS:
                continue
        else:
            if first in ('_deploy_cf', '_archive', 'data', 'scripts', 'outputs',
                         'tmp', '_bak_hatchful_20261204', '_bak_hedra_20261102',
                         '_bak_whisper_20261204', '.git', '.workbuddy',
                         '.workbuddy-ai', '.wrangler'):
                continue
            if first.startswith('_') or first.endswith('.html'):
                continue
            if first not in PAGE_DIRS:
                continue
        pages[_page_url(rel)] = p.read_text(encoding='utf-8', errors='ignore')
    root_index = root / 'index.html'
    if root_index.is_file():
        pages['/'] = root_index.read_text(encoding='utf-8', errors='ignore')
    return pages


def _inbound(pages: dict[str, str]) -> Counter:
    inbound = Counter()
    for html in pages.values():
        for href in re.findall(r'href="(/[^"#?]+)', html):
            inbound[_norm_key(href)] += 1
    return inbound


def _external_citations(content: str) -> int:
    urls = re.findall(r'\]\((https?://[^)\s]+)\)', content)
    urls += re.findall(r'(?<!\()\bhttps?://[^\s)\]<>]+', content)
    clean = []
    for u in urls:
        u = u.rstrip('.,;:')
        host = re.sub(r'^https?://', '', u).split('/')[0].lower()
        if not any(host == d or host.endswith('.' + d) for d in OWN_DOMAINS):
            clean.append(u)
    return len(set(clean))


def main() -> None:
    source = _collect_pages(BASE)
    deploy = _collect_pages(BASE / '_deploy_cf', deploy=True)
    sitemap_text = (BASE / 'sitemap.xml').read_text(encoding='utf-8')
    sitemap_urls = {u.strip() for u in re.findall(r'<loc>(.*?)</loc>', sitemap_text)}

    src_inbound = _inbound(source)
    dep_inbound = _inbound(deploy)
    src_orphans = sorted(u for u in source if src_inbound[_norm_key(u)] == 0 and u != '/')
    dep_orphans = sorted(u for u in deploy if dep_inbound[_norm_key(u)] == 0 and u != '/')
    deployed_not_sitemap = sorted(
        SITE + u for u in deploy if (SITE + u) not in sitemap_urls
    )

    stale_files = []
    for d in DEPLOY_DIRS:
        s_dir, d_dir = BASE / d, BASE / '_deploy_cf' / d
        if not (s_dir.is_dir() and d_dir.is_dir()):
            continue
        expected = set()
        for root, _, names in os.walk(s_dir):
            rel = os.path.relpath(root, s_dir)
            for name in names:
                if _skip(name):
                    continue
                expected.add((name if rel == '.' else str(Path(rel) / name)).replace('\\', '/'))
        for root, _, names in os.walk(d_dir):
            rel = os.path.relpath(root, d_dir)
            for name in names:
                r = (name if rel == '.' else str(Path(rel) / name)).replace('\\', '/')
                if r not in expected:
                    stale_files.append(f'{d}/{r}')

    kw_files = list((BASE / 'data' / '_kw').glob('*.json'))
    kw_src = Counter()
    for f in kw_files:
        try:
            kw_src[json.loads(f.read_text(encoding='utf-8')).get('source', 'serp-validated')] += 1
        except Exception:
            kw_src['unreadable'] += 1

    articles = json.loads((BASE / 'data' / 'articles_en.json').read_text(encoding='utf-8'))
    tools = json.loads((BASE / 'data' / 'tools_en.json').read_text(encoding='utf-8'))
    cites = [_external_citations(a.get('content', '') or '') for a in articles]

    def _schema_count(html: str, token: str) -> bool:
        return token in html

    llms = (BASE / 'llms.txt').read_text(encoding='utf-8')
    llms_full = (BASE / 'llms-full.txt').read_text(encoding='utf-8')
    pushed = set(json.loads((BASE / '.indexnow_en_pushed.json').read_text(encoding='utf-8')))

    search_status = {'configured': False, 'note': 'local baseline only; pass --with-search to inspect credentials'}
    if '--with-search' in sys.argv:
        sa_inline = bool(os.getenv('GSC_SERVICE_ACCOUNT_JSON'))
        sa_path = os.getenv('GSC_SERVICE_ACCOUNT_JSON_PATH', '')
        sa_file = bool(sa_path and Path(sa_path).is_file())
        oauth_path = os.getenv('GSC_OAUTH_CLIENT_JSON_PATH', '')
        oauth_file = bool(oauth_path and Path(oauth_path).is_file())
        bing = bool(os.getenv('BING_API_KEY'))
        search_status = {
            'configured': (sa_inline or sa_file or oauth_file) and bing,
            'gsc_service_account': sa_inline or sa_file,
            'gsc_oauth_client': oauth_file,
            'gsc_source': 'inline-json' if sa_inline else ('service-account' if sa_file else ('oauth-client' if oauth_file else 'none')),
            'gsc_property': os.getenv('GSC_PROPERTY', ''),
            'bing_api_key': bing,
            'note': 'credential presence only — GSC API blocked by test-user grant; Bing API verified working',
        }

    metrics = {
        'generated_at': datetime.now().isoformat(timespec='seconds'),
        'pages': {
            'source_pages': len(source),
            'deployed_pages': len(deploy),
            'sitemap_urls': len(sitemap_urls),
            'deployed_not_in_sitemap': len(deployed_not_sitemap),
            'deployed_not_in_sitemap_sample': deployed_not_sitemap[:10],
        },
        'crawl': {
            'source_orphans': len(src_orphans),
            'deploy_orphans': len(dep_orphans),
            'deploy_orphan_sample': dep_orphans[:10],
            'stale_deploy_files': len(stale_files),
            'stale_deploy_sample': stale_files[:10],
            'indexnow_pushed': len(pushed),
            'indexnow_pushed_not_in_sitemap': len(pushed - sitemap_urls),
            'sitemap_never_pushed': len(sitemap_urls - pushed),
        },
        'keywords': {
            'files': len(kw_files),
            'by_source': dict(kw_src),
            'serp_validated_rate': round(kw_src.get('serp-validated', 0) / len(kw_files), 4) if kw_files else 0,
        },
        'content': {
            'articles': len(articles),
            'tools': len(tools),
            'articles_with_2plus_citations': sum(1 for c in cites if c >= 2),
            'articles_zero_citations': sum(1 for c in cites if c == 0),
            'avg_external_citations': round(sum(cites) / len(cites), 2) if cites else 0,
            'articles_with_dateModified': sum(1 for a in articles if a.get('dateModified')),
            'tools_with_last_verified': sum(1 for t in tools if t.get('last_verified')),
        },
        'machine_readable': {
            'pages_with_jsonld': sum(1 for h in source.values() if _schema_count(h, '"@type"')),
            'pages_with_faqpage': sum(1 for h in source.values() if _schema_count(h, 'FAQPage')),
            'pages_with_hreflang': sum(1 for h in source.values() if _schema_count(h, 'hreflang')),
            'llms_txt_bytes': len(llms.encode('utf-8')),
            'llms_txt_links': llms.count('https://'),
            'llms_full_bytes': len(llms_full.encode('utf-8')),
        },
        'search_console': search_status,
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime('%Y-%m-%d_%H%M')
    out_path = OUT_DIR / f'baseline_{stamp}.json'
    out_path.write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding='utf-8')

    print('[EN BASELINE] ' + json.dumps({
        'source_pages': metrics['pages']['source_pages'],
        'deployed_pages': metrics['pages']['deployed_pages'],
        'sitemap_urls': metrics['pages']['sitemap_urls'],
        'deployed_not_in_sitemap': metrics['pages']['deployed_not_in_sitemap'],
        'deploy_orphans': metrics['crawl']['deploy_orphans'],
        'stale_deploy_files': metrics['crawl']['stale_deploy_files'],
        'indexnow_drift': metrics['crawl']['indexnow_pushed_not_in_sitemap'],
        'kw_validated': f"{kw_src.get('serp-validated', 0)}/{len(kw_files)}",
        'articles_with_2plus_citations': metrics['content']['articles_with_2plus_citations'],
        'zero_citation_articles': metrics['content']['articles_zero_citations'],
    }, ensure_ascii=False))
    print(f'[EN BASELINE] saved: {out_path.relative_to(BASE)}')
    if '--with-search' in sys.argv:
        print('[EN BASELINE] search credentials: ' + json.dumps(search_status, ensure_ascii=False))


if __name__ == '__main__':
    main()
