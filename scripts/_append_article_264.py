"""Append article #264 (scheduling tools pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_264.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_264.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-scheduling-software-pricing-2026-calendly-vs-cal-com-vs-savvycal-vs-youcanbookme"

entry = {
    "title": title,
    "seo_title": "Scheduling Software Pricing 2026: Calendly vs Cal.com vs SavvyCal vs YouCanBook.me",
    "slug": slug,
    "date": "2026-12-23",
    "category": "AI Tools",
    "description": (
        "A five-seat team pays $120/mo on Calendly Teams Plus, $60 on Cal.com Teams, "
        "$50 on SavvyCal Basic, and $81 on YouCanBookMe Team for the same round-robin "
        "booking job. December 2026 scheduling software pricing compared: free-tier "
        "limits, seat taxes, payment gating, and the math at 5, 10, and 25 seats."
    ),
    "keywords": (
        "scheduling software,Calendly pricing 2026,Calendly alternatives,Cal.com "
        "pricing,Cal.com vs Calendly,SavvyCal pricing,YouCanBook.me pricing,free "
        "scheduling app,cheapest scheduling tool,scheduling tool for teams,round-robin "
        "scheduling,Calendly vs SavvyCal"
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
