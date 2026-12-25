"""Append article #267 (business email hosting pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_267.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_267.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-business-email-hosting-pricing-2026-google-workspace-vs-microsoft-365-vs-fastmail-vs-zoho-mail"

entry = {
    "title": title,
    "seo_title": "Business Email Hosting Pricing 2026: Google Workspace vs Microsoft 365 vs Fastmail vs Zoho Mail",
    "slug": slug,
    "date": "2026-12-26",
    "category": "Developer Infrastructure",
    "description": (
        "A ten-person team can run custom-domain email for $120 a year on Zoho Mail Lite, "
        "$360 on Fastmail Basic, or $840 on Google Workspace Business Starter and Microsoft 365 "
        "Business Basic — and $2,820 on Microsoft 365 Business Standard with Copilot. December 2026 "
        "business email hosting pricing compared: official rate cards, storage meters, Copilot "
        "bundling, annual bills at 5-50 seats, and the costs missing from pricing pages."
    ),
    "keywords": (
        "business email hosting pricing,business email vs productivity suite,Google Workspace pricing 2026,"
        "Microsoft 365 pricing 2026,Fastmail pricing,Zoho Mail pricing,Google Workspace alternatives,"
        "Microsoft 365 alternatives,Fastmail vs Google Workspace,cheapest business email hosting,"
        "free business email with custom domain,custom domain email pricing"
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
