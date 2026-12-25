"""2026-12-25 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (2 candidates -> 2 kept, ids 101-102 unchanged):
- 101 (The Decoder, Omni-CoWork meeting-to-file benchmark) KEPT. Full text is
  paywalled after the lede; Chinese reprint (163.com, 18:24) confirms the same
  lede facts with no additional hard numbers. Verified facts used only from the
  accessible lede: Alibaba + several universities built Omni-CoWork; agents
  watch a meeting and apply participants' decisions directly to files (e.g.
  chart color) without written instructions; best models rarely got everything
  right while humans completed most tasks. No numbers invented. Boilerplate
  "The article ... appeared first on The Decoder ." removed from summary.
- 102 (The Decoder, Slashy Prose / EcoGPT EcoHuman-1 + EcoSlop-9B) KEPT.
  Verified full text + Slashy's official labs.slashy.com/prose page: Prose
  $1/$2.50 per million input/output tokens, Pangram 27/30 and GPTZero 28/30,
  EcoHuman-1 + EcoSlop-9B weights on Hugging Face, EcoSlop-9B 61.4% on
  rewritten text at 1% false positive, StealthGPT retest 1/5 passed both.
  Not a duplicate of 20261206-101 (Pangram CEO 65.17% mixed text) or
  20261120-006 (Stanford court filings): different events and actors.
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
SRC = os.path.join(BASE, "data", "news_2026-12-25_pm_en.json")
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
        "20261225-101",
        "20261225-101",
        "Alibaba researchers build Omni-CoWork benchmark for meeting-to-file editing agents",
        "Researchers at Alibaba and several universities built Omni-CoWork, a benchmark that asks AI agents to watch a meeting video and carry out the participants' decisions directly as edits to files such as presentations, without written instructions. Even the best models rarely completed all the changes correctly, while humans finished most tasks.",
        "The benchmark isolates a gap that ordinary coding and document tasks hide: turning ambiguous, overlapping human talk into a precise edit requires resolving who overruled whom, not just transcribing speech. For teams eyeing automated meeting follow-through, the gap between near-perfect step accuracy and full-task success is what breaks trust, since one wrong chart forces a human to review everything. That makes explicit confirmation of decisions a practical prerequisite rather than a nicety.",
    ),
    (
        "20261225-102",
        "20261225-102",
        "Slashy Labs and EcoGPT release models to rewrite AI text and evade detectors",
        "Slashy Labs launched Prose at $1 per million input and $2.50 per million output tokens, while EcoGPT released rewriter EcoHuman-1 and detector EcoSlop-9B on Hugging Face. In company tests, Prose passed Pangram on 27 of 30 drafts and GPTZero on 28 of 30, while EcoSlop-9B caught 61.4% of rewritten text; no independent testing confirms the claims.",
        "Both firms are selling the same bet from opposite sides: detection odds improve only as fast as rewriting models degrade them. EcoGPT's own numbers make the ceiling obvious, since its purpose-built detector still misses nearly 40% of rewritten text when false positives are minimized. For educators and publishers relying on percentage scores, the practical takeaway is that detector output cannot prove authorship; StealthGPT's retest of five public Prose samples, where only one passed both Pangram and GPTZero, underlines how fragile in-house benchmarks are.",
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
