"""2026-12-26 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (3 candidates -> 2 kept, ids renumbered 101-102):
- 101 (The Decoder, Nature study on hallucinated citations) KEPT -> 101.
  Cross-checked with UC Berkeley Haas newsroom (Dec 23, 2026) for exact
  numbers: 128,193 hallucinated citations in 2025 across arXiv, bioRxiv,
  SSRN and PubMed Central; 46% of 134 confirmed bioRxiv fake citations
  persisted into published articles; 78% of arXiv fakes passed the
  pre-posting screen. The Decoder boilerplate sentence stripped.
- 102 (MarkTechPost, "Top 20 AI Technologies of 2026") DELETED. Full text
  confirms a listicle/field guide explainer rather than a single hard news
  event; consistent with the established explainer/listicle exclusion rule
  (2026-12-04, 12-12, 12-13, 12-16, 12-22, 12-23, 12-24).
- 103 (The Decoder, Alibaba HappyShrimp 2.0) KEPT -> 102. Cross-checked
  with Alibaba Cloud Model Studio official doc (updated Dec 25, 2026):
  up to 3 reference clips, 10s-10min, 44.1 kHz MP3/WAV, 0.2/0.4 CNY per
  track. No duplicates with morning file or last 3 days in history.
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
SRC = os.path.join(BASE, "data", "news_2026-12-26_pm_en.json")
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
        "20261226-101",
        "20261226-101",
        "Nature study finds over 100,000 AI-generated fake citations in 2025",
        "A Nature study co-authored by Cornell and UC Berkeley researchers estimates 128,193 hallucinated citations appeared across arXiv, bioRxiv, SSRN and PubMed Central in 2025, based on millions of papers. About 46 percent of 134 confirmed fake references in bioRxiv preprints persisted into published journal articles, and 78 percent of arXiv fakes passed the site's pre-posting screen.",
        "The study's most useful detail is that fake references are spread thinly across many papers rather than concentrated in a few fraudulent ones, which is exactly the pattern that defeats spot-checking. A 46 percent survival rate through peer review means journals are not verifying titles even when tooling to match them against citation databases exists. For publishers and anyone relying on AI-assisted search, reference lists now need machine validation, and the bias toward prominent male scholars in fabricated credits quietly skews who gets cited next.",
    ),
    (
        "20261226-103",
        "20261226-102",
        "Alibaba releases HappyShrimp 2.0 music model with singing voice cloning",
        "Alibaba released HappyShrimp 2.0, a music model that clones singing voices from up to three reference recordings and generates tracks from 10 seconds to 10 minutes at 44.1 kHz. It supports text-to-music, editing and lyrics in Chinese, English and Korean. Alibaba Cloud charges 0.2 yuan per track without reference audio and 0.4 yuan with it, and requires permission before using others' voices.",
        "The flat per-track price makes reference audio a modest upsell rather than a premium tier, while the API's permission requirement sits awkwardly beside a default audible AI disclosure that developers can switch off. That puts enforcement on downstream apps: Suno verifies ownership with a spoken phrase, whereas HappyShrimp leans on terms of use. For music platforms already building voice-mimicry detection, ten-minute tracks and multi-reference mixing widen the surface they must police, and the flat fee keeps high-volume generation cheap.",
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
