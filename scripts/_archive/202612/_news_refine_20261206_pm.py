"""2026-12-06 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (3 candidates, all kept, ids unchanged 101..103):
- 101 (Pangram CEO's own accuracy disclosure): no same-event entry in the am
  file or the last three days' store. Cross-checked with The Decoder full text
  quoting Max Spero directly: 1/10,000 false positives on fully human text,
  65.17% correct on mixed texts, ~28% called human, ~7% fully AI, 75% token
  accuracy on alternating sentences. Self-reported company tests, stated as
  such. Keep.
- 102 (Stanford cross-model factual representation transfer): not in am/store.
  The Decoder article was published tonight; the underlying study is Hazy
  Research's 2026-11-25 "Plato's Key". Cross-checked against the primary report:
  12 base LLMs / 8 families / 1.5B-27B, closed-form rotation + scale, 41%
  median transfer vs 55% self-swap, 18% dark-memory recovery, 99% chained
  rotation retention. Distinct from all PQC/alignment entries. Keep.
- 103 (Amazon Chronos-3): no same-event entry in am/store (Crashtral and
  CodonFM are different domain models). Cross-checked against Amazon Science
  blog and HF model card: five Apache 2.0 sizes 25M-1.5B, 32,768 context,
  Qwen3-Embedding-0.6B text encoder, ~30% fev-text error cut, first on
  fev-bench/GIFT-Eval/TIME. Keep.
- category / published_at / source / source_url untouched; counts only decrease.
- Probe BEFORE write (reuse gate constants + user spec 40..100 commentary),
  read pristine candidates from .bak so reruns are idempotent, read-back
  assertion after write. No copy2: .bak must never be overwritten by refined
  data (see 2026-12-04 incident).
"""
import json
import os
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-06_pm_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

SPECS = [
    (
        "20261206-101",
        "Pangram CEO says detector identifies just 65% of mixed human AI texts",
        "Pangram CEO Max Spero says users overtrust the detector: its false-positive rate on fully human writing is one in 10,000, but in company tests it labeled only 65.17 percent of mixed human-AI texts as mixed. Nearly 28 percent were called human and about 7 percent fully AI-generated; alternating human and AI sentences were classified correctly at just 75 percent of tokens.",
        "Using detector scores as evidence in a dispute runs into an asymmetry: near-zero false positives on fully human prose make Pangram look reliable, yet the category that mirrors normal writing assistance is where it fails most. An accusation built on a mixed-text score can sound precise while being wrong about a third of the time. Spero's disclosure draws a line between detecting wholesale generation and judging how much help went into a draft, two tasks users routinely collapse into one. Moderation teams should treat that boundary as a reliability limit, not a threshold to tune away.",
    ),
    (
        "20261206-102",
        "Stanford researchers find 12 language models share a reusable factual space",
        "Stanford researchers transferred internal signals between 12 language models from eight families, spanning 1.5B to 27B parameters, without retraining. A closed-form rotation and one scale let a donor model's key replace the recipient's, recovering 18 percent of facts the recipient stored but failed to recall. Chained rotations retained 99 percent of a direct map's accuracy, pointing to a shared lower-dimensional factual space.",
        "The result separates two claims often blended together. Geometrically similar activations had been reported; showing that a rotated key from one frozen model can make another answer differently is a functional test, and the 41 percent median against a 55 percent self-swap ceiling shows how much of the gap remains. Recovering dark memories is the sharper finding: some recall failures look like retrieval problems rather than missing weights. Nothing here writes new knowledge into the recipient, and the mapping needs paired facts to fit, so this is a probe of representation alignment, not a plug-in memory bus.",
    ),
    (
        "20261206-103",
        "Amazon releases Chronos-3 time series models with 32K context and text steering",
        "Amazon released Chronos-3, an Apache 2.0 time series foundation model family in five sizes from 25M to 1.5B parameters. It forecasts zero-shot with up to 32,768 steps of context, and plain-text notes about holidays or launches can steer predictions through a frozen Qwen3-Embedding-0.6B encoder. Text context cut forecast error about 30 percent on Amazon's fev-text benchmark; the largest model ranked first on fev-bench, GIFT-Eval and TIME.",
        "Forecasters have long had to manufacture numeric covariates for anything outside a time series: holidays, store openings, traffic handovers. Letting an LLM translate messy notes into a restricted vocabulary moves that work into a documented pipeline, and the published figures make the trade-off concrete: roughly 12 times faster and about 98 percent cheaper than having the same LLM revise each forecast, with two to three points of skill given up. Open Apache 2.0 weights and small CPU-friendly sizes matter more than benchmark wins, since teams can test text steering locally before adding a Bedrock dependency.",
    ),
]

out = []
for iid, title, summary, commentary in SPECS:
    src = by_id[iid]
    out.append({
        "id": iid,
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
