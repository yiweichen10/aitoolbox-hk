"""2026-12-16 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (6 candidates -> 4 kept, ids renumbered 101-104):
- 101 (The Verge "AI shopping is glitchy, messy, and maybe great for business"): DROPPED.
  Feature essay that opens on the 1916 Piggly Wiggly grocery store and meanders
  through agentic shopping; no single hard news event, no independent hard
  facts/numbers, and the upstream summary is literally truncated with "[...]".
  Delete per 12-04 "Reframing reality" / 12-12 "AI fan films" feature precedents.
- 102 (The Decoder MemCtrl / ChatGPT & Claude forget personal data): KEPT.
  Verified against the primary source (NUS + ETH Zurich, arXiv 2612.16892) and
  the BAAI Chinese roundup: 39.4-64.7% controlled cases disclosed, 16/24 fields
  in the case study, six memory systems + 2 chatbots, three settings. Sources
  conflict on which ChatGPT/Claude build was tested, so no version is named.
- 103 (MarkTechPost NVIDIA Nemotron 3.5 Decision): DROPPED. SAME release as
  this morning's 20261216-002 (TechCrunch), same model, same day. The pm item
  only adds technical benchmark granularity (66 AA index, 1 forward pass) from
  the same occurrence; per "same occurrence, more detail != new fact", delete.
- 104 (The Decoder Google Lyria 4): KEPT. Verified full text: maps structure
  before generating, up to 5 min at 48 kHz, six-language translation, section/
  lyric/stem editing, upload own riffs, rollout in Flow Music/AI Studio/YouTube
  Shorts/Gemini API.
- 105 (TechCrunch Meta Muse India): KEPT. Distinct from prior Instinct/WhatsApp
  and Muse Ember items: the new fact is the India launch. Verified full text:
  iOS first, 500M+ WhatsApp users, Rs1,599/Rs8,999 tiers, Sensor Tower 35M
  downloads / $3.1M net revenue, 64% paid ads. Note the running figures are
  Sensor Tower estimates, NOT Meta's own reporting.
- 106 (MarkTechPost Base Labs Nibbling): KEPT. Distinct from Inkling 2 Mini /
  Mini Base history items: this post-trains Inkling 2 Small (594B/17B active).
  Verified: 44.5 vs 45.0 on 15 unseen benchmarks, 35% fewer output tokens,
  gated non-commercial weights.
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
SRC = os.path.join(BASE, "data", "news_2026-12-16_pm_en.json")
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
        "20261216-102",
        "20261216-101",
        "MemCtrl benchmark finds ChatGPT and Claude reuse details asked to be forgotten",
        "NUS and ETH Zurich researchers built MemCtrl to test whether AI agents obey memory-control requests. Across six memory systems plus ChatGPT and Claude, no system honored all three settings: Incognito, Forget and Withhold. ChatGPT and Claude disclosed restricted details in 39.4 to 64.7 percent of controlled cases; in one case ChatGPT filled 16 of 24 form fields with facts it had agreed to forget.",
        "Memory control is failing at the storage layer, not the model layer. The benchmark's strongest systems filter at write time, which works for Incognito but collapses once a fact already lives in memory, where Withhold control was effectively absent across every system. That distinction matters to anyone shipping an agent: a delete button in settings is not the same as a model that can interpret a request not to use a fact right now. Teams should treat memory writes as an auditable decision point rather than trusting post-hoc deletion prompts.",
    ),
    (
        "20261216-104",
        "20261216-102",
        "Google releases Lyria 4 music model with section editing and audio upload",
        "Google DeepMind released Lyria 4, a music model that maps a song's tempo, instruments and lyrics before generating audio. It makes tracks up to five minutes at 48 kHz and lets users replace sections, swap lyrics or stems, and translate songs into six languages while preserving voice and melody. Users can start from their own guitar riffs or humming. Rollout covers Flow Music, AI Studio, YouTube Shorts and Gemini API.",
        "The interesting shift is from generation to editing. Earlier music models forced a full regeneration for any change; Lyria 4 plans structure first, which gives text prompts discrete targets like a stem or a lyric line. That is what turns a novelty demo into something a producer could actually use. The stated limits, very short edits, time signature changes and pronunciation, sit exactly where a structured plan is hardest to revise. Its six-language voice-preserving translation extends the same trick beyond composition.",
    ),
    (
        "20261216-105",
        "20261216-103",
        "Meta launches Muse AI agent in India on iOS first",
        "Meta launched its Muse AI agent in India on iOS, with Android to follow, after recent EU and Brazil rollouts. WhatsApp's largest market has more than 500 million users. Power and Maximum tiers cost Rs 1,599 and Rs 8,999 a month. Muse connects to Zomato, Swiggy and Uber Parcel and supports UPI payments, while Sensor Tower estimates 35 million downloads and $3.1 million in net in-app revenue since September.",
        "India is a real-scale test of Muse's free-tier economics. The Rs 1,599 and Rs 8,999 tiers sit near ChatGPT Plus locally, so pricing is not the differentiator; distribution is. Meta can place Muse where WhatsApp already lives, yet each agent runs in a dedicated virtual machine, and its executives openly describe balancing compute cost against free availability. Sensor Tower's finding that 64 percent of downloads came from paid ads suggests an install base that was bought rather than earned, which makes local integrations like Zomato and UPI the more durable moat.",
    ),
    (
        "20261216-106",
        "20261216-104",
        "Base Labs releases Nibbling, a post-trained Inkling 2 Small",
        "Base Labs, Baseten's research arm, released Nibbling, a post-trained version of Thinking Machines' Inkling 2 Small. On 15 benchmarks it never trained on, Nibbling scores 44.5 against the base model's 45.0 while using 35 percent fewer output tokens. The 594B mixture-of-experts model keeps 17B parameters active per token. Weights are gated under a non-commercial research license, unlike the base model's Apache 2.0 terms.",
        "Nibbling is an efficiency play dressed as a model release: the headline number is a 35 percent token cut, not an accuracy gain, and on held-out benchmarks the score actually slips by half a point. The useful idea is the training pipeline, three specialist teachers distilled into one student, but that only worked after a strict audit kept 11.4 percent of 13,698 coding tasks because judges were open to prompt injection. With gated non-commercial weights, the work reads as a method paper for the research community rather than a deployable model.",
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
