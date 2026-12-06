"""Self-check for the status page pricing article (#248) before appending."""
import os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md_path = os.path.join(BASE, "scripts", "_tmp_article_248.md")
with open(md_path, "r", encoding="utf-8") as f:
    lines = f.read().split("\n")

title = lines[0]
body = "\n".join(lines[1:])

errors, warnings = [], []

# 1. PK count: exactly 4 in body (intro, H2, fit body, bottom line)
PK = "status page pricing"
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
    print(f"[TABLE] {len(data_rows)} data rows x {cols} cols")
if best < 4 * 100 + 4: errors.append("no table with >=4 rows and >=4 cols")

# 6. Internal links >= 2, targets exist
links = re.findall(r"\]\((/articles/[^)]+|/tools/[^)]+)\)", body)
print(f"[LINKS] internal links: {len(links)}")
for l in links:
    if l.startswith("/articles/"):
        p = os.path.join(BASE, "articles", l[len("/articles/"):].strip("/"))
    else:
        p = os.path.join(BASE, "tools", l[len("/tools/"):].strip("/"))
    ok = os.path.isdir(p)
    print(f"   {l} -> exists: {ok}")
    if not ok: errors.append(f"broken internal link: {l}")
if len(links) < 2: errors.append("internal links < 2")

# 7. Long-tail keyword presence
LONGTAILS = ["Statuspage pricing", "Statuspage alternatives", "free status page",
             "Instatus vs Statuspage", "Better Stack status page",
             "UptimeRobot status page", "status page subscriber limit",
             "cheap status page for SaaS", "white-label status page"]
for kw in LONGTAILS:
    n = low.count(kw.lower())
    print(f"[KW] '{kw}': {n} {'OK' if n > 0 else 'MISSING'}")
    if n == 0: errors.append(f"missing long-tail: {kw}")
for kw in LONGTAILS:
    if PK.lower() in kw.lower():
        errors.append(f"long-tail '{kw}' contains PK phrase")

# 8. Slug uniqueness
import json
data = json.load(open(os.path.join(BASE, "data", "articles_en.json"), encoding="utf-8"))
SLUG = "best-status-page-pricing-2026-statuspage-vs-instatus-vs-better-stack-vs-uptimerobot"
dup = any(a.get("slug") == SLUG for a in data)
print(f"[SLUG] '{SLUG}' unique: {not dup}")
if dup: errors.append("slug already exists")

# 9. Topic collision scan (word-boundary regex)
for a in data:
    s = a.get("slug", "")
    if re.search(r"(^|[^a-z])status[- ]?page([^a-z]|$)", s) or "statuspage" in s \
       or "instatus" in s or "uptimerobot-status" in s:
        errors.append(f"possible topic collision: {s}")

print("\n--- RESULT ---")
if errors:
    print("FAILURES:")
    for e in errors: print("  -", e)
    sys.exit(1)
print("ALL CHECKS PASSED")
