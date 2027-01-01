"""Append article #274 (WebRTC API pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_274.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_274.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-webrtc-api-pricing-2027-livekit-vs-daily-vs-agora-vs-realtimekit-vs-vonage"

entry = {
    "title": title,
    "seo_title": "WebRTC API Pricing 2027: LiveKit vs Daily vs Agora",
    "slug": slug,
    "date": "2027-01-02",
    "category": "Developer Infrastructure",
    "description": (
        "Five official rate cards checked on January 2, 2027 show an eight-fold spread at 1 million "
        "HD participant-minutes: $530 LiveKit Scale, $2,079 Cloudflare RealtimeKit, $3,965 Agora, "
        "$4,124.90 Daily, $4,229.50 Vonage. Free tiers, recording meters, and compliance add-ons compared."
    ),
    "keywords": (
        "WebRTC API pricing,LiveKit pricing,Daily.co pricing,Agora RTC pricing,"
        "Cloudflare RealtimeKit pricing,Vonage Video API pricing,cheapest WebRTC API,"
        "free WebRTC API,WebRTC participant minutes cost,LiveKit vs Daily,Agora vs LiveKit,"
        "video API pricing for developers,WebRTC API alternatives,WebRTC recording pricing"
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
