"""2026-12-28 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 1 kept, id 101):
- 101 (The Verge, "The AI race to where?") DELETED. Opinion/essay on the pace
  of the AI race, truncated RSS summary ("[...]"), no single hard news event;
  consistent with established explainer/opinion exclusion rule.
- 102 (The Decoder, Google Ad Manager AI-agent access policy) KEPT -> 101.
  Read full article plus cross-checks (Search Engine Roundtable / PPC Land /
  WebProWorld for the Dec 17 and Dec 22 customer emails and Dec 23 Ginny
  Marvin clarification): from January 2027, unauthorized AI agents and
  autonomous browsers cannot access Google Ad Manager and other Platforms
  Program Policies products (including Display & Video 360); Google Ads is
  not covered and has no blanket agent ban per Ads Product Liaison Ginny
  Marvin. Decoder's Dec 28 update carries this clarification, and no prior
  EN brief covers the event. Boilerplate "The article ... appeared first
  on The Decoder ." stripped from summary.
- 103 (The Decoder, DeepMind "mosaic intelligence" / coordination) DELETED.
  Paywalled feature explaining the October 2026 theoretical paper
  "Organizing Intelligence" (arXiv:2611.05417, Imas/Koh/Legg, Oct 29-31),
  not a new event on Dec 28; explainer/feature exclusion rule.
- 104 (MarkTechPost, "What Is a Decision Model?") DELETED. Field-guide
  explainer, no single hard news event.
- Probe BEFORE write; read pristine candidates from .bak so reruns are
  idempotent; read-back assertion after write. Never copy2 over existing .bak
  (see 2026-12-04 incident).
"""
import json
import os
import shutil
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-28_pm_en.json")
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
        "20261228-102",
        "20261228-101",
        "Google requires permission for AI agents on Google Ad Manager platforms from January 2027",
        "Starting January 2027, AI agents and autonomous browsers need explicit Google permission to access Google Ad Manager and other platforms including Display & Video 360 under an updated Prohibited Activities policy. Google Ads is not covered; its liaison said there is no blanket agent ban and pointed to the Google Ads API.",
        "For agencies running browser-based automation on Google's enterprise ad stacks, the rule draws a hard line between scripting a logged-in interface and calling an authorized API. The distinction is about auditability: browser agents act under a human session, leaving no clean record of which tool changed a budget or pulled a report. It also narrows the market for AI tools that click through ad dashboards while making official API integrations the safer build target.",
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
