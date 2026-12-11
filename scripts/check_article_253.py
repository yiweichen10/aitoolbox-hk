"""Self-check for the data warehouse pricing article (#253) before appending."""
import os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_253.md")
with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")

title = lines[0]
body = "\n".join(lines[1:])

errors, warnings = [], []

# 1. PK count: exactly 4 in body (intro, H2, fit body, bottom line)
PK = "data warehouse pricing"
pk_cs = body.count(PK)
pk_ci = body.lower().count(PK.lower())
print(f"[PK] body case-sensitive: {pk_cs} | case-insensitive: {pk_ci}")
if pk_cs != 4 or pk_ci != 4:
    errors.append(f"PK count != 4 (cs={pk_cs}, ci={pk_ci})")

first_h2 = body.find("\n## ")
intro = body[:first_h2]
h2s = re.findall(r"^## .+$", body, re.M)
bottom_line_zone = body[body.rfind("## The bottom line"):]
if PK not in intro: errors.append("PK missing in intro")
if not any(PK in h for h in h2s): errors.append("PK missing in an H2")
if PK not in bottom_line_zone: errors.append("PK missing in bottom line")
print(f"[PK] intro={PK in intro}, H2={any(PK in h for h in h2s)}, bottom={PK in bottom_line_zone}")
print(f"[PK] title contains PK: {PK.lower() in title.lower()}")

# 2. Banned words
BANNED = ["leverage", "utilize", "seamlessly", "game-changing", "empower", "streamline",
          "delve into", "transformative", "comprehensive", "revolutionize", "cutting-edge",
          "as an AI", "in conclusion", "In conclusion"]
low = body.lower()
hits = [w for w in BANNED if w.lower() in low]
print(f"[BANNED] hits: {hits if hits else 'none (OK)'}")
if hits: errors.append(f"Banned words found: {hits}")

# 3. Word count (full file, \S+ tokens)
words = len(re.findall(r"\S+", title + "\n" + body))
print(f"[WORDS] {words} {'OK' if 2200 <= words <= 2800 else 'FAIL (2200-2800)'}")
if not (2200 <= words <= 2800): errors.append(f"word count {words} out of range")

# 4. FAQ H2 with >= 3 H3
faq_pos = low.find("## frequently asked questions")
h3s_after = re.findall(r"^### .+$", body[faq_pos:], re.M) if faq_pos >= 0 else []
print(f"[FAQ] exists: {faq_pos >= 0}, H3 count: {len(h3s_after)}")
if faq_pos < 0: errors.append("missing FAQ H2")
if len(h3s_after) < 3: errors.append("FAQ H3 < 3")

# 5. Tables: at least one >=4 rows x >=4 cols
tables = re.findall(r"(?:^\|.*\|\s*$\n?)+", body, re.M)
best = 0
for t in tables:
    rows = t.strip().split("\n")
    data_rows = [r for r in rows if not re.match(r"^\|[\s\-|:]+\|$", r)]
    cols = data_rows[0].strip().strip("|").count("|") + 1 if data_rows else 0
    best = max(best, len(data_rows) * 100 + cols)
print(f"[TABLES] {len(tables)} tables; best score (rows*100+cols): {best}")
if not tables or best < 4 * 100 + 4:
    errors.append("no table with >=4 rows and >=4 cols")

# 6. Internal links (markdown, /articles/ or /tools/, >= 2)
links = re.findall(r"\]\((/articles/[^)]+|/tools/[^)]+)\)", body)
print(f"[LINKS] {len(links)} internal links")
for l in links: print("   -", l)
if len(links) < 2: errors.append("fewer than 2 internal links")

# validate link targets exist
import json
art_path = os.path.join(BASE, "data", "articles_en.json")
with open(art_path, "r", encoding="utf-8") as f:
    arts = json.load(f)
slugs = {a["slug"] for a in arts}
for l in links:
    if l.startswith("/articles/"):
        target = l[len("/articles/"):].rstrip("/")
        if target not in slugs:
            errors.append(f"internal link target missing: {l}")
        elif not l.endswith("/"):
            errors.append(f"internal link missing trailing slash: {l}")

# 7. Long-tail keyword presence
longtails = ["Snowflake pricing 2026", "BigQuery pricing", "Redshift Serverless pricing",
             "ClickHouse Cloud pricing", "Snowflake credits cost", "BigQuery on-demand pricing",
             "cheapest data warehouse", "ClickHouse vs Snowflake", "data warehouse cost calculator"]
lt_low = body.lower()
for kw in longtails:
    present = kw.lower() in lt_low
    print(f"[KW] '{kw}': {'OK' if present else 'MISSING'}")
    if not present: errors.append(f"long-tail missing: {kw}")

# 8. Slug collision scan (word-boundary)
slug = "best-data-warehouse-pricing-2026-snowflake-vs-bigquery-vs-redshift-vs-clickhouse-cloud"
print(f"[SLUG] proposed: {slug}")
print(f"[SLUG] exists already: {any(a['slug'] == slug for a in arts)}")
if any(a['slug'] == slug for a in arts): errors.append("slug collision")
for kw in ["snowflake", "bigquery", "redshift", "clickhouse", "warehouse"]:
    hits2 = [a['slug'] for a in arts if re.search(r"\b" + re.escape(kw), a['slug'])]
    if hits2: print(f"[COLLISION] '{kw}': {hits2}")

print("\n=== RESULT ===")
if errors:
    print("FAIL:")
    for e in errors: print(" -", e)
    sys.exit(1)
print("ALL CHECKS PASSED")
