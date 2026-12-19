"""2026-12-19 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 3 kept, ids 101-103 already contiguous):
- 101 (The Decoder Neel Nanda resigns): KEPT. Verified full text: Neel Nanda,
  longtime head of Google DeepMind mechanistic interpretability, resigned;
  warns safety research can't keep pace; "3-12 months of safety via reading
  the chain-of-thought left"; AGI as early as 2027; joining METR for embedded
  alignment evals; cites California SB 27. Distinct from am 005 (OpenAI
  oversight study) and all recent history - new resignation event.
- 102 (The Decoder Muse Glimmer 1.5): KEPT. Verified full text: open 30B model,
  keeps Glimmer 1.0 architecture, better coding + shorter reasoning, 4-bit
  needs 24GB VRAM / 512K context, 32GB / 1M context, AA Intelligence Index
  v5.1 score 31 = top open model under 50B, hallucination 84% -> 34% via 51%
  refusal on hardest questions, Apache 2.0. Distinct from 12-16/17/18 Muse
  agent/voice/India items - this is an open weight model release.
- 103 (MarkTechPost Liquid AI ParaTTT): KEPT. Verified full text: parallel
  training for TTT layers with deep MLP memory, 340M/1.3B research models,
  56,900 vs 7,800 tok/s = 7.3x, beats Gated DeltaNet & Mamba-2 on SWDE/FDA,
  SWDE 41.9% vs 32.5% at 340M, MIT license. New research release.
- 104 (MarkTechPost Muse Realtime Voice $0.02/min): DROPPED as DUPLICATE of
  20261218-101 (The Decoder, "Meta releases Muse Realtime Voice speech-to-
  speech model for developers"). Same single release event: identical AA
  Speech-to-Speech Index 87, $1.41/hour input-audio total, 70+ languages
  trained / 11 verified, 200+ voices, speech-to-speech + background agent.
  The $0.02/minute is the same launch's list-price framing, not an
  independent new fact -> delete per "same occurrence, more granularity is
  not a new fact". Counts only decrease.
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
SRC = os.path.join(BASE, "data", "news_2026-12-19_pm_en.json")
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
        "20261219-101",
        "20261219-101",
        "Neel Nanda resigns from Google DeepMind, warns of losing control of AI",
        "Neel Nanda, head of interpretability at Google DeepMind, resigned, warning AI safety research cannot keep pace. He estimates only 3-12 months of protection remain from reading models' chains of thought as they reason internally, and says AGI could arrive as early as 2027. He is joining METR to run embedded alignment evaluations and calls on governments to intervene while regulation is still possible.",
        "Chain-of-thought monitoring has been the industry's main practical guardrail because it is cheap to inspect, and Nanda's 3-12 month estimate is a concrete warning that this guardrail degrades as models reason without writing it out. That pushes the burden onto interpretability, which he says is not close to ready. His move to METR is telling: he wants evaluators inside labs with access to training procedures and incident logs, not outside critics reading public benchmarks. For regulators, a possible 2027 AGI timeline against slow legislative cycles is the argument for acting now, not after the next incident.",
    ),
    (
        "20261219-102",
        "20261219-102",
        "Meta releases Muse Glimmer 1.5 open model that runs on a single 24GB GPU",
        "Meta released Muse Glimmer 1.5, an open 30-billion-parameter model that improves coding with shorter reasoning chains and fewer tool calls. Its 4-bit version runs on a 24GB GPU with 512,000-token context, or one million tokens at 32GB. It scores 31 on Artificial Analysis Intelligence Index v5.1, ahead of every open model under 50 billion parameters, and cuts hallucination rate from 84 percent to 34 percent under Apache 2.0.",
        "The interesting number here is not the parameter count but the memory footprint: 30 billion parameters at 4-bit fitting on a consumer 24GB card puts frontier-adjacent open weights on a desk, changing who can fine-tune without a cluster. The hallucination improvement is largely refusal behavior, as the model declines the hardest questions instead of answering confidently, so users should not read the 84-to-34 drop as better factual knowledge. Apache 2.0 matters commercially, removing the revenue thresholds that gate rival open licenses. Being the top open model under 50 billion still leaves larger closed systems ahead.",
    ),
    (
        "20261219-103",
        "20261219-103",
        "Liquid AI releases ParaTTT to parallelize test-time training, 7.3 times faster than TTT-MLP",
        "Liquid AI released ParaTTT, a training algorithm that parallelizes test-time training layers with deep MLP memories by refining update estimates. Its 340M model trains at 56,900 tokens per second, 7.3 times the 7,800 of TTT-MLP, and beats Gated DeltaNet and Mamba-2 on SWDE and FDA extraction benchmarks at both 340M and 1.3B. The code ships under an MIT license.",
        "ParaTTT attacks a real bottleneck: expressive recurrent memories recall more but have been slow to train because their updates are sequential, which is why linear-state alternatives like Mamba dominated. The parallel-refinement trick gets TTT-MLP training speed without flattening the memory back into a linear state, and the MIT license makes it easy to test. The honest caveat is that Transformers still recall more, 54.6 percent versus 41.9 on SWDE at 340M, and a single seed per configuration means the results are promising rather than settled. For memory-constrained sequence work, this widens the options beyond linear recurrent models.",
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
