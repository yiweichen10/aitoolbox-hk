"""Append article #251 (realtime infrastructure pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_251.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_251.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip()
body = "\n".join(lines[1:]).strip()

slug = "best-realtime-infrastructure-pricing-2026-pusher-vs-ably-vs-pubnub-vs-supabase-realtime"

entry = {
    "title": title,
    "seo_title": "Realtime Infrastructure Pricing 2026",
    "slug": slug,
    "date": "2026-12-10",
    "category": "AI Infrastructure",
    "description": (
        "The same 1,000-user chat app costs $25 at Supabase, $29 at Ably, $98 at PubNub "
        "and $99 at Pusher. December 2026 pricing, metering traps and ROI math for all four."
    ),
    "keywords": (
        "realtime infrastructure pricing,Pusher pricing 2026,Pusher vs Ably,Ably pricing,"
        "PubNub alternatives,Supabase Realtime pricing,Pusher alternatives,"
        "cheapest WebSocket provider,free WebSocket service"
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
