"""Append article #256 (ecommerce platform pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_256.md (title line stripped).
Also fixes the pre-existing "# " prefix bug in article #255's title field.
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_256.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-ecommerce-platform-pricing-2026-shopify-vs-medusa-vs-saleor-vs-swell"

entry = {
    "title": title,
    "seo_title": "Ecommerce Platform Pricing 2026: Shopify vs Medusa vs Saleor vs Swell",
    "slug": slug,
    "date": "2026-12-15",
    "category": "AI Tools",
    "description": (
        "A $500K store pays $17,848 a year all-in on Shopify Basic and $18,688 on Medusa "
        "Launch — but the crossover points differ. December 2026 ecommerce platform pricing "
        "compared: card-rate ladders, gateway penalties, revenue ceilings and usage metering."
    ),
    "keywords": (
        "ecommerce platform pricing,Shopify pricing 2026,Shopify alternatives,Medusa vs Shopify,"
        "Saleor pricing,Swell pricing,headless commerce platforms,cheapest ecommerce platform,"
        "Shopify transaction fees,open source Shopify alternative"
    ),
    "content": body,
}

with open(json_path, "r", encoding="utf-8") as f:
    articles = json.load(f)

before = len(articles)
articles = [a for a in articles if a.get("slug") != slug]
removed = before - len(articles)

# Fix pre-existing bug: #255 title carries a "# " markdown prefix
fixed_255 = 0
for a in articles:
    if a.get("slug") == "best-newsletter-platform-pricing-2026-beehiiv-vs-substack-vs-ghost-vs-kit":
        t = a.get("title") or ""
        if t.startswith("# "):
            a["title"] = t.lstrip("# ").strip()
            fixed_255 += 1

articles.append(entry)

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)

print(f"removed {removed} existing entry(ies) with slug; fixed {fixed_255} #255 title(s); appended 1; total now {len(articles)}")
