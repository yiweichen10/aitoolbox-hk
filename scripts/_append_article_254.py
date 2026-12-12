"""Append article #254 (e-signature API pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_254.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_254.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip()
body = "\n".join(lines[1:]).strip()

slug = "best-e-signature-api-pricing-2026-docusign-vs-dropbox-sign-vs-signnow-vs-docuseal"

entry = {
    "title": title,
    "seo_title": "E-Signature API Pricing 2026: DocuSign vs Dropbox Sign vs SignNow vs DocuSeal",
    "slug": slug,
    "date": "2026-12-13",
    "category": "AI Development",
    "description": (
        "The same 1,000-document signing workflow costs $200 in DocuSeal completions and "
        "about $3,600 in DocuSign Standard seats. December 2026 e-signature API pricing for "
        "DocuSign, Dropbox Sign, SignNow and DocuSeal — billing models, ROI math and cost traps."
    ),
    "keywords": (
        "e-signature API pricing,DocuSign API pricing,DocuSign envelope limits,"
        "Dropbox Sign API pricing,cheapest e-signature API,free e-signature API,"
        "open source DocuSign alternative,DocuSeal self-hosted,SignNow pricing,"
        "e-signature API for developers"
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
