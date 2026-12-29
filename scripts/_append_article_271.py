"""Append article #271 (ZTNA / business VPN pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_271.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_271.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-zero-trust-network-access-pricing-2026-tailscale-vs-cloudflare-vs-twingate-vs-nordlayer"

entry = {
    "title": title,
    "seo_title": "Zero Trust Network Access Pricing 2026: Tailscale vs Cloudflare vs Twingate vs NordLayer",
    "slug": slug,
    "date": "2026-12-30",
    "category": "Developer Infrastructure",
    "description": (
        "A 25-person zero-trust deployment costs $0 a year on Cloudflare's free tier, $1,500 on Twingate "
        "Teams, $2,400 on Tailscale Standard, and $3,780 on NordLayer Core with its required dedicated IP. "
        "December 2026 pricing compared with verified rate cards, identity provider gates, log retention "
        "windows, tagged server meters, and annual ROI at 5 to 250 seats."
    ),
    "keywords": (
        "zero trust network access pricing,Tailscale pricing 2026,Tailscale vs Cloudflare Zero Trust,"
        "Twingate pricing,Cloudflare Zero Trust pricing,Zscaler alternatives,cheapest business VPN,"
        "free VPN for small business,NordLayer pricing,Tailscale vs Twingate,"
        "best VPN alternative for teams,ZTNA pricing per user"
    ),
    "content": body,
}

with open(json_path, "r", encoding="utf-8") as f:
    articles = json.load(f)

before = len(articles)
articles = [a for a in articles if a.get("slug") != slug]
removed = before - len(articles)

articles.append(entry)

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)

print(f"removed {removed} existing entry(ies) with slug; appended 1; total now {len(articles)}")
