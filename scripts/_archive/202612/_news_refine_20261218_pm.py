"""2026-12-18 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (7 candidates -> 5 kept, ids renumbered 101-105):
- 101 (MarkTechPost "Leaving Kilo Code? 5 AI Coding Agents"): DROPPED.
  Listicle/roundup of 5 alternative coding agents, no single hard news event,
  summary literally truncated with "Here are 5 maintained alternatives".
  Article Confirm: Anaconda acquired Kilo July 15 (old), v7 rebuild May 5
  (old), rest is tool comparisons with GitHub stars/prices. Delete per
  12-04 "Reframing reality" / 12-12 "AI fan films" / 12-16 "AI shopping"
  / 12-17 "10 charts" feature precedents.
- 102 (The Decoder Mistral 5 Flash AA 40): DROPPED as DUPLICATE of 104.
  Same Mistral 5 Flash/Nano release event as 104 (MarkTechPost), differing
  only in framing (benchmark rank vs specs). Merge 102's unique facts
  (AA 40 = 14 above Large 4, best open model outside China, Kimi 47 /
  DeepSeek 41 higher) into kept 104's summary/commentary.
- 103 (The Decoder Meta Muse Realtime Voice): KEPT. Verified full text:
  speech-to-speech model, hands hard tasks to text model/agent, AA
  Speech-to-Speech Index 87, $1.41/hour input audio, 200+ voices, 70+
  languages trained / 11 verified, Meta Model API + LiveKit + Pipecat.
  Distinct from 20261217-004 (Muse on smart glasses), 20261217-105 (Muse
  image/video), 20261216-103 (Muse India) - developer voice API launch.
- 104 (MarkTechPost Mistral 5 Flash/Nano): KEPT (merged 102). Verified
  two sources (MarkTechPost + The Decoder full text): Flash 422.1B/24.1B,
  Nano 95.2B/6.7B, 1M context, NVIDIA Nemotron Coalition co-pretrain,
  AA index Flash 40 / Nano 36, modified MIT (MaaS + $1B revenue need
  separate deal), Flash tops AA Cyber Index 65. Kimi K3.1 Pro 47 /
  DeepSeek V4.1 Flash 41 above Flash.
- 105 (The Verge Meta Louisiana data center / BAAJA): KEPT. Verified full
  text: LPSC approved Entergy's 7 gas-fired plants for Meta rural Louisiana
  data center; Sierra Club calls it unlawful under BAAJA (signed earlier
  this month); sole dissenting commissioner Davante Lewis says evidence
  does not show compliance; first state test of the new law.
- 106 (TechCrunch Thinking Machines Inkling Interaction): KEPT. Verified
  full text: real-time voice/video/screen-share model, limited preview +
  free US web demo, listens/responds concurrently, hands tasks to bg
  agents, self-reported 86.9 vs Gemini 4 Live 86.6, 0.55s vs 0.41s first
  speech, ~410B params (up from 276B in May), developer waitlist.
- 107 (TechCrunch India deep tech / Tracxn): KEPT as industry report news
  with hard numbers, not a pure opinion feature. Tracxn report released
  Thursday: first-time deep tech funding fell 53% to 84 in 2026, total
  funding +38% to record $3.1B, rounds -42% to 348, top 10 >half capital;
  Copperhead (Bengaluru circuit-board AI) incorporating in US after Indian
  VCs declined. Category/source/published_at untouched; counts only decrease.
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
SRC = os.path.join(BASE, "data", "news_2026-12-18_pm_en.json")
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
        "20261218-103",
        "20261218-101",
        "Meta releases Muse Realtime Voice speech-to-speech model for developers",
        "Meta made Muse Realtime Voice available to developers via its Model API, LiveKit and Pipecat. The speech-to-speech model replies in a synthetic voice while handing complex tasks to a text model or the developer's own agent. It scores 87 on the Artificial Analysis Speech-to-Speech Index at $1.41 per hour of input audio, trains on over 70 languages and offers more than 200 voices.",
        "Splitting speech generation from reasoning is a pragmatic architecture: the voice layer stays responsive while a heavier model handles the thinking, which is how voice agents avoid the silences that break a conversation. Shipping this as an API rather than only inside Meta's own Muse agent gives developers a speech layer they can pair with any backend, including a rival's model. The 87 score still trails Google's Gemini Live Duplex 1 at 91, so this is credible but not leading; per-hour audio pricing will matter more than rank for agents run at scale.",
    ),
    (
        "20261218-104",
        "20261218-102",
        "Mistral releases Mistral 5 Flash and Nano open-weight MoE models with 1M-token context",
        "Mistral released Mistral 5 Flash (422B total, 24B active) and 5 Nano (95B total, 6.7B active) as open-weight mixture-of-experts previews with 1M-token context, co-pretrained with NVIDIA. Flash scores 40 on the Artificial Analysis Intelligence Index, 14 points above Large 4 and the highest of any open model built outside China, though Kimi K3.1 Pro and DeepSeek V4.1 Flash score higher. Both use a modified MIT license.",
        "The headline is efficiency rather than frontier capability: Flash matches models many times its active size by routing across 512 experts, and Nano fits on a single H100, which puts capable open weights within reach of teams without a large GPU budget. The modified MIT license is the real catch, since cloud resellers and companies above $1 billion revenue must negotiate separately, so this is not the unrestricted Apache licensing rivals use. Being the best open model outside China also underscores how far Chinese labs have pulled ahead, with Kimi and DeepSeek still scoring higher.",
    ),
    (
        "20261218-105",
        "20261218-103",
        "Louisiana regulators approve seven gas plants for Meta data center despite new permitting law",
        "Louisiana's Public Service Commission approved utility Entergy's plan to build seven gas-fired power plants to power Meta's planned data center. The Sierra Club says the approval is unlawful under the Bipartisan American Affordability and Jobs Act signed earlier this month, which requires data centers to pay for infrastructure built to serve them. The lone dissenting commissioner said the evidence does not yet show compliance with the new law.",
        "This is the first test of a law written to stop utilities from shifting data-center costs onto households, and the signal is not encouraging: seven new gas plants for one facility is exactly the build-out Congress tried to put on a stricter footing. The dissenting commissioner's concern about compliance matters more than the approval itself, because it turns an energy-siting decision into a legal question about whether regulators read the new rules correctly. For communities near AI infrastructure, the fight over who pays is likely to be decided in court rather than at the commission.",
    ),
    (
        "20261218-106",
        "20261218-104",
        "Thinking Machines launches Inkling Interaction real-time model in limited preview",
        "Thinking Machines Lab released Inkling Interaction, a real-time voice, video and screen-sharing model, in a limited preview via a free web demo. It listens and responds at once, runs continuously and hands harder tasks to background agents. On the company's own benchmarks it edges Gemini 4 Live on speech-to-speech, 86.9 to 86.6, but starts slower at about 0.55 seconds versus 0.41. The model has roughly 410 billion parameters.",
        "A model that decides whether to jump in or stay quiet is a different product from a voice assistant that always answers, and the more useful shape for a tutor or collaborator that must wait its turn. The self-reported edge over Gemini 4 Live is narrow and comes with a slower time to first speech, so the demo is proof of architecture rather than superiority. The parameter jump from 276 billion in May to about 410 billion shows how fast the company is shipping, but a waitlist-only developer preview limits who can put that architecture to work.",
    ),
    (
        "20261218-107",
        "20261218-105",
        "Tracxn report: India first-time deep tech funding fell 53% in 2026",
        "A Tracxn report released Thursday found the number of Indian deep tech startups securing first investment fell 53% to 84 in 2026, even as total funding rose 38% to a record $3.1 billion. The number of rounds dropped 42% to 348, with the ten largest taking more than half the capital. Copperhead, a Bengaluru circuit-board AI startup, is incorporating in the US after failing to raise from Indian firms.",
        "Rounds falling 42% while dollars rise 38% is the clearest sign that capital is concentrating in a few large bets rather than spreading across the ecosystem, which is exactly the environment where a young deep tech startup with no track record struggles. Copperhead's founder says local investors lacked the technical background to assess a printed-circuit-board tool and wanted to wait for Series A, so the company is moving its IP and part of its team to the US. That talent-and-IP outflow is the real cost of a risk-averse local investor base, more than the headline drop in first-time deals.",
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
