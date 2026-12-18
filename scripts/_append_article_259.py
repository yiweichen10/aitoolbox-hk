"""Append article #259 (domain registrar pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_259.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_259.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-domain-registrar-pricing-2026-cloudflare-vs-porkbun-vs-namecheap-vs-godaddy"

entry = {
    "title": title,
    "seo_title": "Domain Registrar Pricing 2026: Cloudflare vs Porkbun vs Namecheap vs GoDaddy",
    "slug": slug,
    "date": "2026-12-18",
    "category": "AI Tools",
    "description": (
        "Verisign raised .com wholesale to $10.98 on November 1, 2026, and the same domain now "
        "costs $11.16 at Cloudflare, $11.81 at Porkbun, $19.98 at renewal on Namecheap, and about "
        "$25 at GoDaddy. December 2026 domain registrar pricing compared: promo fine print, transfer "
        "math, free-feature fine print, and the five-year totals."
    ),
    "keywords": (
        "domain registrar pricing,cheapest domain registrar,Cloudflare Registrar review,"
        "GoDaddy renewal prices,Namecheap renewal price,Porkbun pricing,domain transfer pricing,"
        "free WHOIS privacy,best domain registrar for developers,Verisign price increase,"
        "ICANN fees,.com renewal cost"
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
