"""Append article #255 (newsletter platform pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_255.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_255.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip()
body = "\n".join(lines[1:]).strip()

slug = "best-newsletter-platform-pricing-2026-beehiiv-vs-substack-vs-ghost-vs-kit"

entry = {
    "title": title,
    "seo_title": "Newsletter Platform Pricing 2026: beehiiv vs Substack vs Ghost vs Kit",
    "slug": slug,
    "date": "2026-12-14",
    "category": "AI Marketing",
    "description": (
        "1,000 paid subscribers at $10/mo costs about $16,200 a year on Substack and $348-$588 "
        "on beehiiv, Ghost or Kit. December 2026 newsletter platform pricing compared — billing "
        "models, crossover math and cost traps."
    ),
    "keywords": (
        "newsletter platforms,beehiiv pricing 2026,Substack fees,Substack vs beehiiv,"
        "Ghost Pro pricing,Kit pricing,cheapest newsletter platform,free newsletter platform,"
        "best newsletter platform for paid subscriptions,newsletter platform for paid subscriptions"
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
