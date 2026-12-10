"""Append article #252 (webhook delivery services pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_252.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_252.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip()
body = "\n".join(lines[1:]).strip()

slug = "best-webhook-delivery-services-pricing-2026-hookdeck-vs-svix-vs-convoy-vs-hook0"

entry = {
    "title": title,
    "seo_title": "Webhook Delivery Services Pricing 2026",
    "slug": slug,
    "date": "2026-12-11",
    "category": "AI Infrastructure",
    "description": (
        "The same 1 million webhook events a month costs $68.70 on Hookdeck, about $65 on "
        "Svix, roughly $64 on Hook0, and $0 self-hosted on Convoy. December 2026 pricing, "
        "metering traps and ROI math for all four."
    ),
    "keywords": (
        "webhook delivery services pricing,Hookdeck pricing 2026,Svix pricing,"
        "Hookdeck vs Svix,Svix alternatives,Hook0 pricing,cheapest webhook service,"
        "free webhook service,webhook retry"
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
