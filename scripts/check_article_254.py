"""Validate article #254 (e-signature API pricing) draft before appending."""
import re
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md = os.path.join(BASE, "scripts", "_tmp_article_254.md")

with open(md, encoding="utf-8") as f:
    lines = f.read().split("\n")
title = lines[0].strip()
body = "\n".join(lines[1:]).strip()

PK = "e-signature api pricing"
pk_cs = body.count("e-signature API pricing")
pk_ci = len(re.findall(re.escape(PK), body, re.IGNORECASE))
words = len(re.findall(r"\S+", body))

BANNED = ["leverage", "utilize", "utilise", "seamlessly", "game-changing", "game changing",
          "empower", "streamline", "delve", "transformative", "comprehensive",
          "revolutionize", "revolutionise", "cutting-edge", "cutting edge",
          "as an AI", "in conclusion"]
low = body.lower()
banned_hits = [b for b in BANNED if b.lower() in low]

LONGTAILS = ["DocuSign API pricing", "DocuSign envelope limits", "Dropbox Sign API",
             "cheapest e-signature API", "free e-signature API",
             "open source DocuSign alternative", "DocuSeal self-hosted",
             "SignNow pricing", "embedded signing", "e-signature API"]
missing_lt = [t for t in LONGTAILS if t.lower() not in low]

links = re.findall(r"\]\((/articles/[^)]+)\)", body)
h2 = [l for l in lines if l.startswith("## ")]
h3 = [l for l in lines if l.startswith("### ")]
tables = [l for l in lines if l.startswith("|")]

print(f"title: {title}")
print(f"words (body, \\S+): {words}  -> {'OK' if 2200 <= words <= 2800 else 'FAIL'}")
print(f"PK case-sensitive: {pk_cs}  case-insensitive: {pk_ci}  -> {'OK' if pk_cs == 4 and pk_ci == 4 else 'FAIL'}")
print(f"long-tails missing: {missing_lt if missing_lt else 'none'}")
print(f"banned words: {banned_hits if banned_hits else 'none'}")
print(f"H2 count: {len(h2)}  H3 count: {len(h3)}")
print(f"FAQ H2 present: {'Frequently Asked Questions' in body}")
print(f"internal links: {links}")
print(f"table lines: {len(tables)}")

# validate internal links exist
import json
arts = json.load(open(os.path.join(BASE, "data", "articles_en.json"), encoding="utf-8"))
slugs = {a["slug"] for a in arts}
bad = [l for l in links if l.strip("/").replace("articles/", "") not in slugs]
print(f"broken internal links: {bad if bad else 'none'}")
