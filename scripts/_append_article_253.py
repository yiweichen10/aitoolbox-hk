"""Append article #253 (data warehouse pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_253.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_253.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip()
body = "\n".join(lines[1:]).strip()

slug = "best-data-warehouse-pricing-2026-snowflake-vs-bigquery-vs-redshift-vs-clickhouse-cloud"

entry = {
    "title": title,
    "seo_title": "Data Warehouse Pricing 2026: Snowflake vs BigQuery vs Redshift vs ClickHouse",
    "slug": slug,
    "date": "2026-12-12",
    "category": "AI Infrastructure",
    "description": (
        "The same 2 TB workload costs $116/month on BigQuery on-demand and $286/month on "
        "Snowflake Standard — and the ranking flips for always-on workloads. December 2026 "
        "list prices, billing-model traps and ROI math for Snowflake, BigQuery, Redshift and "
        "ClickHouse Cloud."
    ),
    "keywords": (
        "data warehouse pricing,Snowflake pricing 2026,BigQuery pricing,"
        "Redshift Serverless pricing,ClickHouse Cloud pricing,Snowflake credits cost,"
        "BigQuery on-demand pricing,cheapest data warehouse,ClickHouse vs Snowflake,"
        "data warehouse cost calculator"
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
