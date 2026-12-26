"""Append article #268 (payment gateway pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_268.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_268.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-payment-gateway-pricing-2026-stripe-vs-paypal-vs-braintree-vs-square-vs-adyen"

entry = {
    "title": title,
    "seo_title": "Payment Gateway Pricing 2026: Stripe vs PayPal vs Braintree vs Square vs Adyen",
    "slug": slug,
    "date": "2026-12-27",
    "category": "Developer Infrastructure",
    "description": (
        "A $49 US card order costs $1.72 on Stripe, $2.20 on PayPal Checkout, and $1.71 on PayPal "
        "Braintree — a 29% spread worth roughly $5,000 a year at $500K volume. December 2026 payment "
        "gateway pricing compared: official US rate cards, international and dispute add-ons, "
        "Adyen Interchange++, ACH caps, and where the real costs hide."
    ),
    "keywords": (
        "payment gateway pricing,Stripe vs PayPal,Stripe pricing 2026,PayPal merchant fees,"
        "Adyen pricing,PayPal Braintree pricing,cheapest payment gateway,Stripe alternatives,"
        "PayPal alternatives,payment processing fees for small business,interchange plus pricing,"
        "international card processing fees"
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
