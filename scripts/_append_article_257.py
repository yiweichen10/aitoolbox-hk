"""Append article #257 (API gateway pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_257.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_257.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-api-gateway-pricing-2026-kong-vs-aws-api-gateway-vs-apigee-vs-tyk"

entry = {
    "title": title,
    "seo_title": "API Gateway Pricing 2026: Kong vs AWS API Gateway vs Apigee vs Tyk",
    "slug": slug,
    "date": "2026-12-16",
    "category": "AI Tools",
    "description": (
        "Routing 10M calls a month costs $10 on AWS HTTP APIs, $565 on Apigee, and $1,825 "
        "on Kong Konnect. December 2026 API gateway pricing compared: call fees, environment "
        "charges, request overages, and the crossover points between Kong, AWS, Apigee and Tyk."
    ),
    "keywords": (
        "API gateway pricing,Kong pricing 2026,AWS API Gateway cost per million requests,"
        "Apigee pricing,Tyk pricing,Kong alternatives,cheapest API gateway,free API gateway,"
        "open source API gateway,Kong vs AWS API Gateway,API management platform"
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
