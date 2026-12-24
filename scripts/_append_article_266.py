"""Append article #266 (managed DNS pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_266.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_266.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-managed-dns-pricing-2026-cloudflare-vs-route53-vs-google-cloud-dns-vs-dnsimple"

entry = {
    "title": title,
    "seo_title": "Managed DNS Pricing 2026: Cloudflare DNS vs Route 53 vs Google Cloud DNS vs DNSimple",
    "slug": slug,
    "date": "2026-12-25",
    "category": "Developer Infrastructure",
    "description": (
        "A five-zone, 10-million-query month costs $0 on Cloudflare DNS, $5.00 on Google "
        "Cloud DNS, $6.50 on Amazon Route 53, and $10.30 on DNSimple Solo — same job, 2x "
        "spread before failover. December 2026 managed DNS pricing compared: zone fees, "
        "query tiers, routing policies, health checks, the Route 53 alias loophole, and "
        "real invoices at 5, 25, and 100 zones."
    ),
    "keywords": (
        "managed DNS pricing,DNS hosting pricing,Route 53 pricing 2026,Cloudflare DNS pricing,"
        "Google Cloud DNS pricing,DNSimple pricing,Route 53 alternatives,cheapest managed DNS,"
        "free DNS hosting,managed DNS vs registrar DNS,DNS failover pricing,authoritative DNS"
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
