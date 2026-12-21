"""Append article #262 (time series database pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_262.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_262.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-time-series-database-pricing-2026-influxdb-vs-timescale-vs-victoriametrics-vs-tdengine"

entry = {
    "title": title,
    "seo_title": "Time Series Database Pricing 2026: InfluxDB vs Timescale vs VictoriaMetrics vs TDengine",
    "slug": slug,
    "date": "2026-12-21",
    "category": "AI Tools",
    "description": (
        "An eight-panel Grafana dashboard refreshing every 30 seconds costs $82.94/month in "
        "InfluxDB Cloud Serverless query fees alone — and $0 extra on Tiger Cloud's $36 plan. "
        "December 2026 time series database pricing compared: InfluxDB's four usage vectors, "
        "Tiger capacity bundles, VictoriaMetrics benchmarked tiers, and TDengine's per-tag "
        "model, with real bills at three workload sizes."
    ),
    "keywords": (
        "time series databases,time series database pricing,InfluxDB pricing 2026,Timescale "
        "Cloud pricing,Tiger Cloud pricing,VictoriaMetrics pricing,TDengine pricing,InfluxDB "
        "alternatives,time series database for IoT,cheapest time series database,VictoriaMetrics "
        "vs InfluxDB,InfluxDB Cloud Serverless cost"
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
