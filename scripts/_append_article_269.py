"""Append article #269 (team chat software pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_269.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_269.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-team-chat-software-pricing-2026-slack-vs-microsoft-teams-vs-google-chat-vs-mattermost"

entry = {
    "title": title,
    "seo_title": "Team Chat Software Pricing 2026: Slack vs Teams vs Google Chat vs Mattermost",
    "slug": slug,
    "date": "2026-12-28",
    "category": "Developer Infrastructure",
    "description": (
        "Microsoft 365 Business Basic costs $7.00 with Teams and $5.40 without — an implicit "
        "$1.60 price for the chat platform Slack sells at $7.25 to $15.00 a seat. December 2026 "
        "team chat software pricing compared across Slack, Microsoft Teams, Google Chat, and "
        "Mattermost, with official rate cards, SSO paywalls, AI bundles, and 5/25/100-seat ROI."
    ),
    "keywords": (
        "team chat software pricing,Slack pricing 2026,Slack vs Microsoft Teams,"
        "Microsoft Teams pricing,Slack alternatives,cheapest team chat software,"
        "free team chat app,Mattermost pricing,Google Chat pricing,"
        "Microsoft Teams Essentials,Slack Business+ pricing,"
        "best team chat for small business"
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
