"""2026-12-09 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates, all kept, ids unchanged 101..104):
- 101 (Reflection Robotics RM-1, TechCrunch): distinct funding/product event,
  no same-event entry in the am file (6 items) or last-three-days store. Full
  text cross-checked: $12M seed closed in July, co-led by Cota Capital and
  Fusion Fund; first foundation model RM-1 compatible with millions of factory
  arms; transformer-based, tens of thousands of hours of video, custom camera
  for sub-millimeter precision; founded 2025 by Mousavian/Eppner/Xie. Kept.
- 102 (NY Gov. Hochul AI reforms, The Verge): distinct government event.
  Cross-checked against The Verge full text: 516 proposed regulatory changes
  across 42 agencies, AI sifted 18M words of statute, experts reviewed; it is
  a DRAFT document and the AI-vs-human share is not disclosed -> summary says
  "proposed", does not claim AI authored them. Kept.
- 103 (Google Gemini 4 Live / Live Translate, MarkTechPost): distinct product
  release, no same-event entry (am had Nano Banana 3, a different product).
  Cross-checked against MarkTechPost full text: 0.39s first audio vs 1.18s
  (Gemini 3.8 Live), 70+ languages / 4900+ pairs, 128K context, unchanged
  prices, S2S Index 84.7 (4th), tau-Voice 75.0% behind Phonic 1.1's 82.8%. Kept.
- 104 (SACR security gap analysis, The Decoder): distinct research finding.
  Cross-checked against The Decoder; full analysis is paywalled, so only the
  verified lede facts are used (SACR = Software Analyst Cyber Research; author
  Sean Sosnowski, ex-USMC intelligence analyst; weeks behind; three causes).
  No invented numbers. Kept.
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
SRC = os.path.join(BASE, "data", "news_2026-12-09_pm_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

SPECS = [
    (
        "20261209-101",
        "Reflection Robotics unveils RM-1 robot foundation model for factory arms",
        "Reflection Robotics revealed RM-1, a transformer-based foundation model it says can learn precise factory tasks from a brief demonstration and run on millions of existing robot arms. The startup closed a $12 million seed round in July co-led by Cota Capital and Fusion Fund. RM-1 was trained on tens of thousands of hours of video and uses a custom arm-mounted camera for what the company calls sub-millimeter precision.",
        "The interesting claim is compatibility, not the model: targeting millions of installed factory arms sidesteps a hardware replacement cycle and fits manufacturers loyal to brands their staff can maintain. Training on tens of thousands of hours rather than simulation bets that data efficiency beats synthetic scale. That cuts both ways: it lowers the moat while avoiding the six-to-twelve-month simulation work the founder described at Nvidia. The real test is onboarding time against conventional automation costing millions to install. For factories with frequent product changes, a model relearned from a short demo matters more than a marginal gain in precision.",
    ),
    (
        "20261209-102",
        "New York governor says AI helped produce 516 regulatory reform proposals",
        "New York Governor Kathy Hochul outlined 516 proposed regulatory changes across 42 state agencies in a draft document targeting outdated rules and fees. Staff used AI to sift 18 million words of statute and regulation for candidates, which agency experts reviewed and expanded. Proposals include dropping physical-photo requirements for check-cashing licenses and replacing telegraph notices. The state calls it the broadest such effort, with more changes planned.",
        "The draft status is the caveat: 516 is a proposal list, not enacted reform, and the state did not say how many ideas came from AI versus the experts who reviewed them. The 18-million-word figure measures search scope, not automated rulemaking. Still, the examples are concrete - telegraph notices and check-cashing photo rules are the kind of residue that survives because nobody owns its removal. For other governments, the transferable idea is using models to surface candidates and leaving judgment to agencies. Whether this yields genuine deregulation or a one-time cleanup list depends on the promised follow-up rounds.",
    ),
    (
        "20261209-103",
        "Google releases Gemini 4 Live and Live Translate with 0.39s voice latency",
        "Google DeepMind released Gemini 4 Live, a real-time voice model reaching first audio in 0.39 seconds versus 1.18 for Gemini 3.8 Live, plus Gemini 4 Live Translate covering over 70 languages and 4,900 language pairs. Both run on the Gemini Live API with 128K context at unchanged prices. Artificial Analysis scored the model 84.7 on its speech-to-speech index, fourth overall, and 75.0 percent on tau-Voice behind Phonic 1.1.",
        "Latency is the clearest lever in voice products because it changes how a conversation feels, and a drop from 1.18 to 0.39 seconds is noticeable without instruments. The benchmarks are more mixed than the headline: an independent index puts the model fourth and below Phonic on tau-Voice, so the speed lead is not a sweep. Translation figures also hide a trade-off - starts arrive sooner while per-word lag grew in third-party readings. For Live API developers, unchanged prices and a shared 128K context make this a model swap, not a re-architecture - more useful in practice than the ranking.",
    ),
    (
        "20261209-104",
        "SACR finds unclear ownership leaves firms weeks behind AI-driven attackers",
        "Software Analyst Cyber Research found companies remain weeks behind fixing vulnerabilities that autonomous AI agents now discover cheaply. The analysis, by former US Marine Corps intelligence analyst Sean Sosnowski, traces the gap to unclear ownership of fixes, security checks that create a false sense of protection, and a fragmented security market. Its underlying report is published by an independent research firm and was summarized by The Decoder.",
        "The finding points at process rather than tooling: when discovery is commoditized, the scarce resource becomes the decision to ship a fix and the authority to make it. Unclear ownership is not something a new scanner solves, and a check that signals protection without reducing exposure can delay escalation. For security teams, assignment rules and patch authority matter more than another detection product. The analysis does not say how the weeks-long delay was measured, so the number is a characterization, not a benchmark. That limits generalization, but the diagnosis matches what incident reviews report.",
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
