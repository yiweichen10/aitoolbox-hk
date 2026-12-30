"""Append article #272 (residential proxy pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_272.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_272.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-residential-proxy-pricing-2026-bright-data-vs-oxylabs-vs-decodo-vs-iproyal"

entry = {
    "title": title,
    "seo_title": "Residential Proxy Pricing 2026: Bright Data vs Oxylabs vs Decodo vs IPRoyal",
    "slug": slug,
    "date": "2026-12-31",
    "category": "Developer Infrastructure",
    "description": (
        "100 GB of residential bandwidth costs $275 at Decodo, $350 at Oxylabs Flexible, $499 at "
        "Bright Data's entry monthly plan, and $525 at IPRoyal. December 2026 pricing compared with "
        "verified rate cards, KYC gates, pay-as-you-go rates, non-expiring traffic, and annual ROI "
        "from 10 GB to 1 TB."
    ),
    "keywords": (
        "residential proxy pricing,Bright Data pricing 2026,Oxylabs vs Bright Data,Decodo pricing,"
        "IPRoyal pricing,cheapest residential proxy,Bright Data alternatives,proxy pricing per GB,"
        "residential proxy cost per GB,pay as you go residential proxies,"
        "best residential proxy for web scraping,free residential proxy trial,budget proxy provider"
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
