"""2027-01-02 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (2 candidates -> 1 kept, id 101):
- 101 (The Decoder, China's proposed AI law) KEPT -> 101. Cross-checked
  against primary sources: NPC Observer (Dec 31, 2026 release, public
  comment through Jan 29, 2027, 81 articles in six chapters, emergency
  measures under Art. 63) and the draft's full text on Wikisource
  (Art. 18 open/closed-source synergy, Art. 25 lawful training data with
  copyright compliance, Art. 52 extreme risks, Art. 74 open-source
  developer liability exemption except intent or gross negligence,
  Art. 75 fines up to 10 million yuan, Art. 71 countermeasures).
  Summary rebuilt from primary facts; The Decoder boilerplate tail stripped.
- 102 (The Decoder, "Why AI isn't out to take over the world") DELETED.
  Read full article: an opinion write-up of Sébastien Krier's position
  paper "Intelligence as a Resource" (arXiv:2612.04545), no new
  product/launch/funding/benchmark/hard numbers, no single hard news event.
  Consistent with the established opinion/explainer exclusion rule.
- Semantic dedup against today's am file (4 items) and the last 3 days of
  history: no same-event overlap for the draft AI law.
- Probe BEFORE write; read pristine candidates from .bak so reruns are
  idempotent; read-back assertion after write. Never copy2 over an
  existing .bak (see 2026-12-04 incident).
"""
import json
import os
import shutil
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2027-01-02_pm_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

if not os.path.exists(BAK):
    shutil.copy2(SRC, BAK)

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

# (original_id, final_id, title, summary, commentary)
SPECS = [
    (
        "20270102-101",
        "20270102-101",
        "China's draft AI law would exempt open-source developers from liability",
        "China's legislature published an 81-article draft AI law on December 31 for public comment through January 29, 2027. Article 74 would shield developers who freely license open-source models and disclose their functions and safety risks from liability for others' misuse, excluding intent or gross negligence. Article 75 sets fines up to 10 million yuan for especially serious violations, and the draft leaves AI-training copyright exceptions unresolved.",
        "For Chinese open-weight model makers, the liability carve-out targets a concrete adoption barrier: teams could publish weights without automatically inheriting damages from downstream misuse, as long as they document capabilities and risks up front. That turns safety disclosure into the price of the shield, shifting weight from lawsuits after harm to documentation before release. The draft's silence on training-data copyright means those disputes continue under existing law instead of being settled here.",
    ),
]


def probe(it):
    errs = []
    t, s, c = it["title"], it["summary"], it["commentary"]
    if not t:
        errs.append("empty title")
    if not s:
        errs.append("empty summary")
    if it.get("category") not in G.VALID_CATEGORIES:
        errs.append("bad category %r" % it.get("category"))
    if len(t) > 110:
        errs.append("title too long %d" % len(t))
    if t and t[-1] in G.TRAIL_PUNCT:
        errs.append("title trailing punct %r" % t[-1])
    for label, txt in (("title", t), ("summary", s), ("commentary", c)):
        if G.CJK_RE.search(txt):
            errs.append("CJK in " + label)
        if G.ENTITY_RE.search(txt):
            errs.append("entity in " + label)
    sw = len(s.split())
    if sw > G.MAX_SUMMARY_WORDS:
        errs.append("summary %d words > %d" % (sw, G.MAX_SUMMARY_WORDS))
    if sw < 12:
        errs.append("summary %d words < 12" % sw)
    cw = len(c.split())
    if cw > G.MAX_COMMENTARY_WORDS:
        errs.append("commentary %d words > %d" % (cw, G.MAX_COMMENTARY_WORDS))
    if cw < 40:
        errs.append("commentary %d words < 40" % cw)
    for label, txt in (("summary", s), ("commentary", c)):
        hit = [w for w in G.CLICHE_WORDS if w.lower() in txt.lower()]
        if hit:
            errs.append("%s cliche %s" % (label, hit))
    s30, c30 = s[:30].lower(), c[:30].lower()
    if c30 in s.lower() or s30 in c.lower():
        errs.append("commentary echoes summary opening")
    return errs


out = []
for orig_id, final_id, title, summary, commentary in SPECS:
    src = by_id[orig_id]
    out.append({
        "id": final_id,
        "title": title,
        "summary": summary,
        "category": src["category"],
        "source": src["source"],
        "source_url": src["source_url"],
        "published_at": src["published_at"],
        "commentary": commentary,
    })

all_errs = {it["id"]: probe(it) for it in out}
all_errs = {k: v for k, v in all_errs.items() if v}
if all_errs:
    for iid, e in all_errs.items():
        print("PROBE FAIL", iid, e)
    raise SystemExit("probe failed; nothing written")

ser = json.dumps(out, ensure_ascii=False, indent=1)
json.loads(ser)

with open(SRC, "w", encoding="utf-8") as f:
    f.write(ser)

with open(SRC, encoding="utf-8") as f:
    reread = json.load(f)
assert reread == out, "read-back mismatch"

print("bak:", BAK)
for it in reread:
    print(it["id"],
          "title_len=%d" % len(it["title"]),
          "summary_words=%d" % len(it["summary"].split()),
          "commentary_words=%d" % len(it["commentary"].split()),
          "|", it["title"])
print("OK: %d items written and verified" % len(reread))
