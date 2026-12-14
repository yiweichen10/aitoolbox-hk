"""2026-12-14 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (3 candidates -> 1 kept, id renumbered 101):
- 101 (The Decoder "Video game traps can delay autonomous AI hackers"): DROPPED.
  Read both full texts. This is the SAME Tracebit experiment already reported
  in this morning's 20261213-002 ("Tracebit uses video games to derail AI
  hacking agents", The Verge): identical Tetris/Frogger/NetHack AWS decoy
  setup and the same 21% fewer objectives figure. The Decoder only adds finer
  granularity from the same run (2.7x longer / ~74 min, costs doubled, 7
  models, per-model behaviour). Per "same occurrence, more detail != new
  fact" and the 2026-12-13 AlphaFold Kinome precedent, delete.
- 102 (The Decoder "What happened when Shanghai's AI industry grew too fast
  for the party to keep up"): DROPPED. WSJ-sourced political/personnel
  investigation analysis; no actionable industry hard facts for this site's
  readers and politically sensitive personnel content. Delete per content
  scope and "如实少发不凑数".
- 103 (MIT Tech Review "Doctors are getting paid $500 an hour..."): KEPT.
  First-hand long read with verified business facts. Cross-checked the full
  MIT article plus three independent syndications (technewsreel, techbytes,
  iaminer): Brox >1,000 physicians; oncologists ~$3,000 per clone; Pfizer
  client; $2M/year top tier; 87% vs 48% vendor claim; Toubia's 2,000 twins
  barely beat a demographic-only general model. Note the headline's "$500
  an hour" is not supported by the article body (body says $400 initial call
  / ~$700 total for one doctor), so it is NOT carried into title/summary.
  Title rewritten to the event itself; no CJK, no boilerplate.
- category / published_at / source / source_url untouched; counts only decrease.
- Probe BEFORE write; read pristine candidates from .bak so reruns are
  idempotent; read-back assertion after write. Never copy2 over an existing
  .bak (see 2026-12-04 incident).
"""
import json
import os
import shutil
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-14_pm_en.json")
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
        "20261214-103",
        "20261214-101",
        "Startups pay doctors to train AI clones for pharma market research",
        "Brox signed up over 1,000 physicians to train AI clones that drug firms poll for market research. Oncologists earn about $3,000 per clone, and Pfizer pays up to $2 million a year for top-tier access. Brox claims an 87 percent match with real doctors versus a 48 percent generic-AI baseline, but a Columbia study of 2,000 digital twins found them barely better than a general model given basic demographics.",
        "The commercial logic is clear: a one-off interview fee replaces repeated access to scarce specialists, and the $2 million price tag assumes clients value speed over certainty. The contested part is fidelity. Brox grades each answer against what a doctor actually said, yet the generated reports carried quotes no physician uttered, and Toubia's controlled comparison suggests the interview data may add little beyond demographics. For market researchers, the practical question is whether a plausible synthetic quote is cheaper than a defensible one.",
    ),
]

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
