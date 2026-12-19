"""Append article #260 (message queue pricing) to data/articles_en.json.

Idempotent: removes any existing entry with the same slug first, then appends.
Content is the body of scripts/_tmp_article_260.md (title line stripped).
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_260.md")
json_path = os.path.join(BASE, "data", "articles_en.json")

with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip().lstrip("# ").strip()
body = "\n".join(lines[1:]).strip()

slug = "best-message-queue-pricing-2026-aws-sqs-vs-google-pubsub-vs-azure-service-bus-vs-cloudflare-queues"

entry = {
    "title": title,
    "seo_title": "Message Queue Pricing 2026: AWS SQS vs Pub/Sub vs Service Bus vs Queues",
    "slug": slug,
    "date": "2026-12-19",
    "category": "AI Tools",
    "description": (
        "The same 100M-message workload costs $7.06 on Google Pub/Sub and $124.60 on Cloudflare "
        "Queues. December 2026 message queue pricing compared: AWS SQS, Google Pub/Sub, Azure "
        "Service Bus, and Cloudflare Queues — metering models, batching math, hidden gotchas, "
        "and real bills at 1M, 10M, and 100M messages per month."
    ),
    "keywords": (
        "message queue pricing,AWS SQS pricing,Google Pub/Sub pricing,Azure Service Bus pricing,"
        "Cloudflare Queues pricing,SQS vs Pub/Sub,cheapest message queue,message queue cost "
        "per million messages,free message queue,SQS batching,FIFO queue pricing,message queue "
        "for serverless"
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
