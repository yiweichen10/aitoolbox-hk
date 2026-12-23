"""Append article #265 (business password manager pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_265.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_265.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-business-password-manager-pricing-2026-1password-vs-bitwarden-vs-keeper-vs-dashlane"

entry = {
    "title": title,
    "seo_title": "Business Password Manager Pricing 2026: 1Password vs Bitwarden vs Keeper vs Dashlane",
    "slug": slug,
    "date": "2026-12-24",
    "category": "AI Cybersecurity",
    "description": (
        "A ten-person team pays $240/year on Keeper Business Starter, $299 on 1Password "
        "Teams Starter, $480 on Bitwarden Teams, and $960 on Dashlane Password Management "
        "for the same credential-sharing job. December 2026 business password manager "
        "pricing compared: seat minimums, SSO gating, self-hosting, and the math at 10, "
        "25, and 50 users."
    ),
    "keywords": (
        "password manager pricing,1Password pricing 2026,Bitwarden pricing 2026,"
        "Bitwarden vs 1Password,cheapest business password manager,free business "
        "password manager,Keeper pricing,Dashlane pricing,Bitwarden self-hosted,"
        "password manager for small business,1Password alternatives,team password "
        "manager,business password manager SSO"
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
