"""2026-12-04 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication:
- Drop original 20261204-101 (The Verge "Reframing reality"): it is an
  explainer/feature, not a single news event; the title carries no event and
  the summary is truncated ("[...]"). Its only hard fact, AMD's $8.2B World
  Labs acquisition, is old news (signed Sep 26, closed Nov 16, 2026), not a
  new post-08:40 event. No independent new fact -> drop, do not pad.
- 102 (Meta labeling), 103 (FT report on confidential research triggering PQC
  call), 104 (Qwen4-35B-A3B), 105 (MedGemma 2) are independent new facts.
  103 shares the PQC theme with historical entries but is a distinct fact
  node: the Financial Times attribution plus RSA-2048-not-affected detail.
- Ids renumbered 101..104; category/published_at/source/source_url untouched.
- All subjects and hard numbers cross-checked against source articles online.
- Bak written before overwrite; read-back assertion after write.
"""
import json
import os
import shutil

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SRC = os.path.join(BASE, "data", "news_2026-12-04_pm_en.json")
BAK = SRC + ".bak"

# Read the pristine candidates from .bak so this script is idempotent on rerun.
with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

# (old_id, new_id, title, summary, commentary)
SPECS = [
    (
        "20261204-102", "20261204-101",
        "Meta blocks unlabeled AI content from Instagram recommendations",
        "Meta will block unlabeled photorealistic AI content on Instagram from recommendations and extend its labeling rule to AI-generated images, which previously covered only video and audio. Creators must label their own posts; missing labels cut reach, and repeat offenders lose their entire profile from recommendations. Meta admits its C2PA and IPTC-based detection is error-prone.",
        "Making the recommendation algorithm enforce the label changes the incentive: unnamed synthetic posts no longer just carry a badge, they lose distribution. That targets the synthetic-influencer economy more directly than a disclosure rule, because reach is what those accounts monetize. The honest caveat is self-labeling backed by error-prone detection, so real photos can be mislabeled while AI content slips through. Users will see fewer convincing fakes in feeds, but the burden and the false positives land on ordinary creators, not the platforms generating the media.",
    ),
    (
        "20261204-103", "20261204-102",
        "Confidential Anthropic and OpenAI research prompted post-quantum call",
        "Unpublished research from OpenAI and Anthropic triggered recent encryption warnings from US agencies, the Financial Times reports, signaling AI could threaten current standards sooner than expected. RSA-2048, used for websites and banking, is not affected so far, but the findings touch other algorithms in use, said the UK NCSC chief technology officer. The NSA had asked both labs to pause cryptography research and limit future work to small teams.",
        "The detail that matters is attribution: it was confidential findings, not Anthropic's published theoretical attack, that drove agencies to push post-quantum migration. RSA-2048 remaining untouched narrows the practical risk, yet the request for labs to pause and shrink cryptography teams is a governance signal unusual for frontier research. For security planners, the guidance reinforces harvesting-now, decrypt-later as a live threat even without a broken cipher. The gag on specifics leaves defenders unable to gauge which algorithms are exposed, so they can only follow the migration advice, not verify its urgency.",
    ),
    (
        "20261204-104", "20261204-103",
        "Alibaba releases Qwen4-35B-A3B open-weight MoE with 1M context",
        "Alibaba's Qwen team released Qwen4-35B-A3B, an Apache 2.0 open-weight MoE model with 3B active parameters, a native 1,048,576-token context and text, image and video input. It beats the dense Qwen3.8-27B on all eight benchmarks in Qwen's launch chart, scoring 61.8 on DeepSWE v1.1. In 4-bit quantization it fits in 20.5 to 24.7 GB, so a 24 GB GPU or Mac can run it.",
        "The combination of a million-token context and multimodal input in an Apache 2.0 weight set is the real release, not the self-reported benchmark chart. Roughly 3B active parameters with 4-bit memory under 25 GB puts long-document and video analysis within reach of a single consumer GPU, a shift from the API-only pattern for frontier context windows. The trade is visible in the scores: it beats the older 27B model everywhere but trails Qwen3.8-Flash-Next on five of eight tests. It is a cheap long-context option, not a top-tier reasoning model.",
    ),
    (
        "20261204-105", "20261204-104",
        "Google releases MedGemma 2 open medical model with tool calling",
        "Google released MedGemma 2, an open medical model family built on Gemma 4 that reads clinical text, images and records and calls tools. The 26B MoE scores 86.3 on MedAgentBench, up from 81.3 for Gemma 4 26B, and can query FHIR records, write guideline-score code and cite sources. The smaller E4B runs offline on phones, tablets and laptops in a 4 to 5 GB build.",
        "The meaningful change is from medical Q&A to agentic workflows: FHIR record queries, guideline scoring and cited answers fit into clinician review rather than replacing it. A 26B model at 86.3 on MedAgentBench is a real step over its Gemma 4 base, and the 4 to 5 GB E4B build opens bedside or offline use where data cannot leave a device. Two limits are worth keeping in view: every score is self-reported, and weak results on hard case reasoning show these are assistive tools. The HAI-DEF terms also differ from Gemma 4's Apache 2.0 license, which matters for commercial deployment.",
    ),
]

out = []
for old_id, new_id, title, summary, commentary in SPECS:
    src = by_id[old_id]
    out.append({
        "id": new_id,
        "title": title,
        "summary": summary,
        "category": src["category"],
        "source": src["source"],
        "source_url": src["source_url"],
        "published_at": src["published_at"],
        "commentary": commentary,
    })

ser = json.dumps(out, ensure_ascii=False, indent=1)
json.loads(ser)  # self-check before writing

# .bak already holds the pristine 5 candidates; do not overwrite it here
# (rerunning this idempotent script must keep reading the originals).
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
