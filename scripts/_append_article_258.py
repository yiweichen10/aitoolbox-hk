"""Append article #258 (captcha services pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_258.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_258.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-captcha-services-pricing-2026-turnstile-vs-recaptcha-vs-hcaptcha-vs-friendly-captcha"

entry = {
    "title": title,
    "seo_title": "Captcha Services Pricing 2026: Turnstile vs reCAPTCHA vs hCaptcha vs Friendly Captcha",
    "slug": slug,
    "date": "2026-12-17",
    "category": "AI Tools",
    "description": (
        "Google reCAPTCHA now bills $8 the moment you cross 10,001 assessments, hCaptcha Pro "
        "runs $99 a month, and Cloudflare Turnstile is free at any volume. December 2026 captcha "
        "pricing compared: tier limits, overage rates, GDPR posture, and the 500K-checks crossover math."
    ),
    "keywords": (
        "captcha services,reCAPTCHA alternatives,hCaptcha pricing,Cloudflare Turnstile pricing,"
        "Friendly Captcha pricing,reCAPTCHA Enterprise cost,hCaptcha vs reCAPTCHA,free captcha service,"
        "cheapest captcha service,GDPR compliant captcha,invisible captcha,proof-of-work captcha"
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
