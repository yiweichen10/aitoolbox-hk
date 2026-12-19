"""Append article #261 (issue tracking tools pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_261.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_261.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-issue-tracking-tools-pricing-2026-linear-vs-jira-vs-github-projects-vs-shortcut"

entry = {
    "title": title,
    "seo_title": "Issue Tracking Tools Pricing 2026: Linear vs Jira vs GitHub vs Shortcut",
    "slug": slug,
    "date": "2026-12-20",
    "category": "AI Tools",
    "description": (
        "A 10-developer team pays $480 a year on GitHub Team, $1,017.60 on Jira Standard, "
        "$1,020 on Shortcut, and $1,200 on Linear Basic. December 2026 issue tracking tools "
        "pricing compared: free-tier traps, per-user billing mechanics, Rovo credits, the Jira "
        "Data Center end of life, and real annual bills at 5, 10, 25, and 50 seats."
    ),
    "keywords": (
        "issue tracking tools,Linear vs Jira,Jira pricing 2026,Linear pricing 2026,Jira "
        "alternatives for small teams,GitHub Projects vs Jira,free issue tracking software,"
        "Shortcut pricing,Linear free plan issue limit,Jira Data Center end of life,issue "
        "tracking for developers,cheapest issue tracker"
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
