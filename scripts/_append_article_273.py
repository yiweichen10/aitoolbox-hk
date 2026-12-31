"""Append article #273 (WAF pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_273.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_273.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-web-application-firewall-pricing-2027-cloudflare-vs-aws-waf-vs-sucuri-vs-cloud-armor"

entry = {
    "title": title,
    "seo_title": "WAF Pricing 2027: Cloudflare vs AWS WAF vs Sucuri vs Cloud Armor",
    "slug": slug,
    "date": "2027-01-01",
    "category": "Developer Infrastructure",
    "description": (
        "AWS WAF changes its billing model on February 1, 2027: $0.01 per protected resource-hour "
        "plus $0.60 per million requests, with $5.00/M premium requests. Compare verified 2027 "
        "rate cards for Cloudflare, AWS WAF, Sucuri, Google Cloud Armor, and Imperva, plus three "
        "workload ROI scenarios and the hidden meters that inflate the bill."
    ),
    "keywords": (
        "web application firewall pricing,WAF pricing 2027,AWS WAF pricing,Cloudflare WAF pricing,"
        "Sucuri pricing,Google Cloud Armor pricing,Cloudflare WAF vs AWS WAF,cheapest WAF,free WAF,"
        "WAF cost per million requests,managed WAF service,AWS WAF alternatives,Imperva WAF cost,"
        "WAF for small business"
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
