"""2026-12-12 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (3 candidates -> 2 kept, ids renumbered 101..102):
- 101 (The Verge "AI fan films ... human charm" / Desi Batman): DROPPED.
  This is a film/TV/pop-culture reporter's commentary essay about an
  Indian AI Batman fan-film series, not a hard AI-industry event. The only
  numbers (2,500-5,000 rupees per clip) describe an art project, not an
  industry fact. No independent newsworthy action, no verifiable industry
  metrics. Per "如实少发不凑数" and the 2026-12-04 precedent (deleted The
  Verge "Reframing reality" explainer), delete. Ids renumber: 102->101,
  103->102.
- 102 (OpenAI misses nearly all November targets, still eyes 2027 IPO):
  kept. Distinct from am-002 (GPT-6.3 Astra launch) -- this is a revenue/
  financing story. Cross-checked The Decoder full text citing WSJ figures:
  42% short in enterprise, total revenue +3% from October, GitHub/Jane
  Street/OpenRouter spent 95% less on GPT-6.2 Astra than predecessor,
  ~$750B compute contracts, still targeting IPO H1 2027. Summary compressed
  to <=70 words; "appeared first on The Decoder" boilerplate removed.
- 103 (Thinking Machines Inkling 2 Mini Base): kept. Distinct from history
  20261121-003 (post-trained "Inkling 2 Mini" assistant, Nov 20); this is
  the pretrained Base checkpoint released Dec 11. Cross-checked official HF
  model card: 26.4B total / 5.4B active, looped MoE (24 layers, middle 12
  loop 3x = 48 layer applications, 8 of 128 experts), 512K context, ~20GB
  NVFP4/MXFP8 checkpoint, 32GB+ VRAM, Apache 2.0, research/fine-tuning only.
  "appeared first on MarkTechPost" boilerplate removed.
- category / published_at / source / source_url untouched; counts only decrease.
- Probe BEFORE write (reuse gate constants + user spec 40..100 commentary),
  read pristine candidates from .bak so reruns are idempotent, read-back
  assertion after write. .bak is created from pristine SRC only once;
  never copy2 over an existing .bak (see 2026-12-04 incident).
"""
import json
import os
import shutil
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-12_pm_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

# Idempotent backup: only from pristine SRC, never overwrite an existing .bak.
if not os.path.exists(BAK):
    shutil.copy2(SRC, BAK)

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

# (original_id, final_id, title, summary, commentary)
SPECS = [
    (
        "20261212-102",
        "20261212-101",
        "OpenAI missed nearly all November targets, still eyes 2027 IPO",
        "OpenAI missed nearly all quarterly revenue targets in November, falling 42 percent short in enterprise, according to Wall Street Journal figures. Total revenue rose just 3 percent from October. Weak uptake of GPT-6.2 Astra was the main cause: GitHub, Jane Street and OpenRouter spent 95 percent less on it than on its predecessor. OpenAI still plans an initial public offering in the first half of 2027.",
        "The numbers matter more than the IPO timetable. A 95 percent collapse in spending by three flagship customers points to a product problem, not a sales execution problem, and it arrived only weeks after the previous Astra release. With roughly 750 billion dollars in compute contracts through the decade, missed revenue targets translate directly into financing pressure. Sticking to a 2027 listing may signal confidence, or it may simply reflect that delaying would be read as retreat against an already-public Anthropic.",
    ),
    (
        "20261212-103",
        "20261212-102",
        "Thinking Machines releases 26.4B Inkling 2 Mini Base under Apache 2.0",
        "Thinking Machines Lab released Inkling 2 Mini Base, the pretrained checkpoint behind its Inkling 2 Mini assistant, under Apache 2.0 on Hugging Face and Tinker. The 26.4B looped mixture-of-experts model has 5.4B active parameters and a 512K-token context. The roughly 20GB checkpoint needs GPUs with at least 32GB of memory and ships without chat tuning or safety guardrails, aimed at fine-tuning and alignment research rather than end users.",
        "Releasing the pre-assistant checkpoint is a different proposition from shipping a chatbot. Researchers can now run controlled before-and-after tests on post-training using weights from the same lineage, instead of guessing what instruction tuning and RL changed inside a black box. The looped design packs 48 layer applications into 24 layers of weights, which keeps the file near 20GB but means compute per token is higher than the 3.4B single-pass figure suggests. The honest caveat is that no standalone benchmark suite accompanies the release.",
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
