"""Validate article #268 against SEO/GEO constraints."""
import json
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_268.md")

lines = open(md_path, encoding="utf-8").read().split("\n")
title = lines[0].strip()
body = "\n".join(lines[1:]).strip()

errors = []

# Word count (whitespace-token count, tables included)
words = re.findall(r"\S+", body)
n = len(words)
print(f"word count (body incl tables): {n}")
if not (2200 <= n <= 2800):
    errors.append(f"word count {n} outside 2200-2800")

# Primary keyword exact count
pk = "payment gateway pricing"
cs = body.count(pk)
ci = len(re.findall(re.escape(pk), body, re.IGNORECASE))
print(f"primary keyword '{pk}': case-sensitive={cs}, case-insensitive={ci}")
if cs != 4 or ci != 4:
    errors.append(f"PK count cs={cs} ci={ci}, expected 4/4")

# Long-tail keywords
long_tails = [
    "Stripe vs PayPal", "Stripe pricing 2026", "PayPal merchant fees",
    "Adyen pricing", "PayPal Braintree pricing", "cheapest payment gateway",
    "Stripe alternatives", "PayPal alternatives", "payment processing fees for small business",
    "interchange plus pricing", "international card processing fees",
]
missing = [k for k in long_tails if k.lower() not in body.lower()]
print("long-tails missing:", missing or "none — all present")
if missing:
    errors.append(f"missing long-tails: {missing}")

# Banned words
banned = ["leverage", "utilize", "seamless", "game-changing", "empower",
          "streamline", "delve into", "transformative", "comprehensive",
          "revolutionize", "cutting-edge", "as an AI", "in conclusion"]
hits = []
low = body.lower()
for b in banned:
    if b in low:
        hits.append(b)
print("banned words found:", hits or "none")
if hits:
    errors.append(f"banned words: {hits}")

# H2 / H3 structure
h2s = [l for l in body.split("\n") if l.startswith("## ")]
h3s = [l for l in body.split("\n") if l.startswith("### ")]
print(f"H2 count: {len(h2s)}, H3 count: {len(h3s)}")
if not any("Frequently Asked Questions" in h for h in h2s):
    errors.append("missing FAQ H2")
if len(h3s) < 3:
    errors.append("fewer than 3 FAQ H3s")

# Comparison table: rows and columns
tables = []
cur = []
for l in body.split("\n"):
    if l.strip().startswith("|"):
        cur.append(l.strip())
    else:
        if len(cur) >= 2:
            tables.append(cur)
        cur = []
if len(cur) >= 2:
    tables.append(cur)
for i, t in enumerate(tables):
    cols = t[0].count("|") - 1
    data_rows = len(t) - 1
    print(f"table {i+1}: {data_rows} data rows x {cols} cols")
    if i == 0 and not (data_rows >= 4 and cols >= 4):
        errors.append("comparison table < 4 rows or < 4 cols")

# Internal links
links = re.findall(r"\]\((/articles/[^)]+)\)", body)
print(f"internal links: {len(links)}")
for lk in links:
    print("  ", lk)
    if not lk.endswith("/"):
        errors.append(f"link missing trailing slash: {lk}")
if len(links) < 2:
    errors.append("fewer than 2 internal links")

# Verify link targets exist in articles json
arts = json.load(open(os.path.join(BASE, "data", "articles_en.json"), encoding="utf-8"))
slugs = {a["slug"] for a in arts}
for lk in links:
    slug = lk[len("/articles/"):-1]
    if slug not in slugs:
        errors.append(f"internal link target not found: {slug}")

# Topic collision: slug/phrase scan against existing articles
collision_pats = re.compile(r"\b(payment gateway|payment processing|stripe|paypal|adyen|braintree|square)\b", re.I)
for a in arts:
    s = (a.get("slug", "") + " " + a.get("title", ""))
    if collision_pats.search(s):
        print(f"COLLISION CHECK: {a.get('slug')}")

# GEO opening: first sentence should carry data
first_para = body.split("\n\n")[0]
print("opening snippet:", first_para[:180])

print()
if errors:
    print("FAILURES:")
    for e in errors:
        print(" -", e)
else:
    print("ALL CHECKS PASSED")
