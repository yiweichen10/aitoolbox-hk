"""2026-12-17 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (7 candidates -> 5 kept, ids renumbered 101-105):
- 101 (The Decoder Gemini Live 1 / Duplex 1): KEPT. Verified against The Decoder
  full text: both build on Gemini 4 Live; Live 1 targets production voice agents
  in 70+ languages; Duplex 1 drops strict turn-taking, processing audio, live
  video and its own speech in parallel; ranks first on Artificial Analysis
  Speech-to-Speech Index (Live 1 third); 2,000+ voices, 95% cached-input
  discount, SynthID watermark. Distinct from 20261209-103 (Gemini 4 Live base
  release): this is two derived specialist models.
- 102 (The Decoder Google $1B FTC/COPPA settlement): KEPT. Verified full text
  and Reuters link: $1B, largest-ever COPPA penalty (tops TikTok's $400M);
  schools/parents can opt for Search without AI Overviews/AI Mode/Lens; FTC
  alleges Gemini default-on for under-13 accounts in May 2025, Google disputes.
- 103 (MIT Tech Review "10 charts show what changed in AI in 2026"): DROPPED.
  Year-in-review roundup feature, summary literally truncated with "...", no
  single hard news event, no independently verifiable hard numbers. Delete per
  12-04 "Reframing reality" / 12-12 "AI fan films" / 12-16 "AI shopping"
  feature precedents.
- 104 (MarkTechPost TypeSafe Jev 1.16): KEPT. Verified full text: decision model
  returning typed probabilities, first LTS release guaranteed through at least
  Dec 16 2028, workspaces/HIPAA/US-only endpoint, $0.021 per 1M input until
  Dec 31 then $0.042, 4th of 6 on accuracy but fastest in one small test,
  jev-latest still points to 1.14.
- 105 (MarkTechPost Perplexity Guardian 1 Decider): KEPT. Verified full text:
  security decision model, one forward pass, 0.9229 AUPRC on SecDetect (internal
  benchmark, self-reported), $0.02 per 1M input, Qwen4 MoE replaces dense 27B
  backbone, 4.5x faster than Decider v1.3 on 256K. Recall 34.4% at 1% FPR.
- 106 (TechCrunch "How Higgsfield built a fast-growing business"): DROPPED.
  Startup growth profile/interview feature, summary is a single vague sentence
  with no hard numbers or single verifiable event. Same feature precedent.
- 107 (TechCrunch Meta Muse image/video): KEPT. Verified full text: two models
  Muse Video 2 / Muse Image 2 from Superintelligence Labs, announced by
  Zuckerberg; prompt creation + iteration in app; videos up to 30s chainable
  into longer narratives with consistent characters; built for cross-app
  sharing. Distinct from 20261217-004 (Muse on smart glasses), 20261216-103
  (Muse India) and 20261210-006 (Muse Ember) - new capability, not same event.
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
SRC = os.path.join(BASE, "data", "news_2026-12-17_pm_en.json")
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
        "20261217-101",
        "20261217-101",
        "Google releases Gemini Live 1 and Gemini Live Duplex 1 for voice and video conversations",
        "Google released Gemini Live 1 and Gemini Live Duplex 1, two voice and video models built on Gemini 4 Live. Duplex 1 drops strict turn-taking, processing audio, live video and its own speech in parallel, and ranks first on Artificial Analysis's Speech-to-Speech Index. Live 1 targets production voice agents in over 70 languages. Both offer more than 2,000 voices and a 95 percent discount on cached input tokens.",
        "Splitting a voice family into a production agent and a conversational duplex model is a useful admission that reliability and natural interruption pull in different directions. Dropping strict turn-taking is the harder engineering problem: a model that keeps watching video while it talks changes what voice interfaces can do in support and field work. The cached-input discount matters as much as the benchmark rank, since agent cost is dominated by repeated context rather than generated speech.",
    ),
    (
        "20261217-102",
        "20261217-102",
        "Google pays $1 billion and lets schools opt out of AI search after FTC privacy settlement",
        "Google will pay $1 billion in an FTC settlement, the largest ever penalty for violating US children's online privacy rules, surpassing TikTok's $400 million. Schools and parents can now choose Google Search without AI Overviews, AI Mode or Lens, rolling out over coming months. The FTC also alleges Google enabled Gemini by default for children under 13 in May 2025 without parental consent, a claim Google disputes.",
        "The fine is large, but the structural change is the opt-out: until now schools that disabled Google's AI risked losing Search altogether in 2027. That reversal gives administrators a real choice instead of an ultimatum, and it sets a precedent other vendors will face in education markets. The under-13 Gemini allegation, which Google contests, shows how default-on settings for minors are becoming the enforcement frontier rather than the models themselves.",
    ),
    (
        "20261217-104",
        "20261217-103",
        "TypeSafe AI releases Jev 1.16 decision model with 24-month support",
        "TypeSafe AI released Jev 1.16, a decision model that returns typed answers with probabilities rather than generated text, and its first long-term-support release, guaranteed through at least December 16, 2028. It adds workspaces, HIPAA support and a US-only endpoint. Input costs $0.021 per 1 million tokens until December 31, then rises to $0.042. An independent test ranked it fourth of six decision models on accuracy but fastest.",
        "A guaranteed 24-month lifespan is unusual in a market where model endpoints change without notice, and it targets teams that have been burned by deprecations. The tradeoff is explicit: Jev 1.16 was the fastest but only fourth on accuracy in one small independent test, so buyers are exchanging some correctness for stability and latency. Note the aliases: jev-latest still points to the older 1.14, meaning the support guarantee only applies if developers pin the versioned ID.",
    ),
    (
        "20261217-105",
        "20261217-104",
        "Perplexity releases Guardian 1 Decider, a security detection decision model",
        "Perplexity released Guardian 1 Decider, a security detection model that scores logs, agent sessions and tool calls in one forward pass without generating text. It reports 0.9229 AUPRC on SecDetect, Perplexity's internal benchmark, at $0.02 per 1 million input tokens. A Qwen4 mixture-of-experts backbone replaces the earlier dense 27B model; Perplexity says it runs 4.5 times faster than Decider v1.3 on 256K-token inputs. Benchmark figures are self-reported.",
        "Decision models are carving out a niche where a probability is more useful than prose, and security triage fits that well: a policy can be edited as a sentence rather than retrained as a classifier. The low price makes screening every agent session plausible, which is where the real value sits. But the headline score comes from Perplexity's own benchmark, and recall falls to 34 percent at a one percent false-positive rate, so this is a filter for humans to review, not an autonomous gate.",
    ),
    (
        "20261217-107",
        "20261217-105",
        "Meta adds image and video generation to its Muse agent",
        "Meta added image and video generation to its consumer agent Muse through two new models, Muse Video 2 and Muse Image 2, from its Superintelligence Labs. Users can create clips from prompts and edit them inside the app. Videos run up to 30 seconds but can be chained into longer narratives with consistent characters and settings. Outputs are built for sharing across Meta's apps and messaging channels.",
        "Meta is treating Muse as a distribution surface for generated media rather than a standalone assistant feature: the output is built to travel through WhatsApp, Instagram and Messenger, not to be exported. The 30-second cap keeps generation cheap while character-consistent chaining gives the illusion of longer stories. That framing makes the small-business ad pitch plausible, but it also means the same tool lowers the cost of holiday spam across every Meta property, a tradeoff the company has not addressed.",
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
