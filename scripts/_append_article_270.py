"""Append article #270 (SSL certificate pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_270.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_270.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-ssl-certificate-pricing-2026-lets-encrypt-vs-zerossl-vs-ssl-com-vs-digicert"

entry = {
    "title": title,
    "seo_title": "SSL Certificate Pricing 2026: Let's Encrypt vs ZeroSSL vs SSL.com vs DigiCert",
    "slug": slug,
    "date": "2026-12-29",
    "category": "Developer Infrastructure",
    "description": (
        "A single-domain TLS certificate costs $0 from Let's Encrypt and $372 a year on DigiCert Basic OV "
        "— a 372x spread for the same encryption, with public certificate lifetimes dropping to 47 days by "
        "March 2029. December 2026 SSL certificate pricing compared across Let's Encrypt, ZeroSSL, SSL.com, "
        "and DigiCert with verified rate cards, warranty fine print, rate limits, and renewal ROI."
    ),
    "keywords": (
        "SSL certificate pricing,DigiCert pricing 2026,Let's Encrypt vs DigiCert,ZeroSSL pricing,"
        "SSL.com pricing,cheapest SSL certificate,free SSL certificate,wildcard SSL certificate cost,"
        "DigiCert alternatives,OV vs DV SSL certificate,SSL certificate cost per year,"
        "best SSL certificate for small business,SSL certificate renewal automation"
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
