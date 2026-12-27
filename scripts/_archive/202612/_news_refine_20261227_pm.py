"""2026-12-27 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 3 kept, ids 101-103):
- 101 (MarkTechPost, CyberTofue Superintelligence 1) KEPT -> 101. MarkTechPost
  was Cloudflare-gated; cross-checked against official GitHub repo
  github.com/CyberTofue/Superintelligence-1: 72.9M params, 20B pretraining
  tokens, v1.1.0, GSM8K 18.95%, SciQ 79.40%, 2048 context, beats GPT-3 175B
  (15.6% GSM8K) despite 2,400x size gap, full training code published.
- 102 (The Decoder, OpenAI stronger BSD conjecture) KEPT -> 102. Read full
  article: GitHub publication of stronger form six days after the weaker-form
  submission on Dec 19; Abhishek Saha's two new theories / four companion
  papers and "RSI-like" remark; both proofs still await independent review.
  Distinct fact node from 20261220-101 (weak BSD proof), so not deduplicated.
- 103 (The Decoder, Tencent Hy World 3) KEPT -> 103. Paywalled lede verified
  against BAAI community report on arXiv:2612.34622: 8K panorama generator,
  coding agent + Blender export, 200-scene third-party eval 3.07/5 vs
  Marble 1.1-Plus 2.67, weakest dimension 3D geometry 2.66. No prior EN entry.
- 104 (MarkTechPost, "Best AI Code Review Tools in 2026") DELETED. Annual
  listicle/field guide, no single hard news event; consistent with the
  established explainer/listicle exclusion rule (2026-12-04, 12-12, 12-13,
  12-16, 12-18, 12-22, 12-23, 12-24, 12-26).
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
SRC = os.path.join(BASE, "data", "news_2026-12-27_pm_en.json")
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
        "20261227-101",
        "20261227-101",
        "CyberTofue releases Superintelligence 1, a 72.9M-parameter reasoning model",
        "CyberTofue's v1.1.0 model was pretrained on 20B tokens and scores 18.95% on GSM8K and 79.40% on SciQ. The 20-layer, 2048-context model reports beating GPT-3 175B on GSM8K despite being 2,400 times smaller, with pretraining, fine-tuning and RL code published on GitHub.",
        "For teams without large GPU budgets, the release is more useful as a reproducible recipe than as a deployable assistant, since an 18.95% GSM8K score trails modern chat models by a wide margin. Publishing the pretraining, distillation and verifiable-reinforcement-learning stages lets researchers test whether depth-wise attention residuals and two rounds of RL explain the gains over much larger legacy models, or whether the benchmark comparisons mostly reflect a different evaluation setup.",
    ),
    (
        "20261227-102",
        "20261227-102",
        "OpenAI says its AI proved the stronger form of the Birch and Swinnerton-Dyer conjecture",
        "OpenAI published a proposed proof of the stronger Birch and Swinnerton-Dyer form on GitHub six days after submitting the weaker-form proof on December 19. London math professor Abhishek Saha says the model produced two new theories, one spanning four companion papers, and calls the pace a sign of recursive self-improvement. Both proofs await independent review.",
        "The distinction between the weaker and stronger forms matters because a stronger claim, if verified, covers more elliptic curves and is harder to discount as a narrow technical case. Saha's recursive-self-improvement remark is his interpretation, not a measured capability result, and neither manuscript has cleared independent review. For researchers, the GitHub artifacts and the two new theories are the substance; the pace of publication alone establishes nothing about model autonomy.",
    ),
    (
        "20261227-103",
        "20261227-103",
        "Tencent releases Hy World 3 to generate editable 3D worlds",
        "Hy World 3 generates an 8K panorama from text or images and uses a coding agent to split out objects into an editable Blender scene. A 200-scene evaluation in Tencent's paper reports a 3.07 out of 5 average, ahead of 2.67 for World Labs' Marble 1.1-Plus, while 3D geometry scored lowest at 2.66.",
        "The useful shift here is from static walkthroughs to asset-level editing: handing a scene to a coding agent makes individual objects movable in Blender, which fits game and robotics pipelines better than a fixed panorama. The 2.66 geometry score backs Tencent's own usability caveat, since downstream simulation and collision depend on clean meshes rather than impressive views. The comparison also comes from Tencent's paper, so independent replication remains the decisive check.",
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
