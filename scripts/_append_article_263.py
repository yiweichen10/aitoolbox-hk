"""Append article #263 (form builder pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_263.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_263.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-form-builder-pricing-2026-tally-vs-typeform-vs-jotform-vs-google-forms"

entry = {
    "title": title,
    "seo_title": "Form Builder Pricing 2026: Tally vs Typeform vs Jotform vs Google Forms",
    "slug": slug,
    "date": "2026-12-22",
    "category": "AI Tools",
    "description": (
        "The same 1,000 form responses per month cost $0 on Tally, $0 on Google Forms, "
        "$34 on Jotform Bronze, and $39 on Typeform Basic. December 2026 form builder "
        "pricing compared: response meters, seat limits, payment-form depth, and three "
        "real bills at 1,000, 5,000, and 10,000 responses per month."
    ),
    "keywords": (
        "form builder pricing,Typeform pricing 2026,Typeform alternatives,Tally vs "
        "Typeform,free form builder,Jotform pricing,Google Forms alternatives,cheapest "
        "form builder,form builder for payments,Tally pricing,Typeform vs Jotform"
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
