"""2026-12-03 EN pm brief refinement (agent-adjudicated, not guessed).

Decisions:
- Drop original 20261203-101 (8-company joint statement, The Verge): same PQC
  declaration event as 102, content is a subset of 102. Keep 102 (fuller:
  agencies warning + HAWK detail + company backing).
- 103/104/105 are independent new facts, kept.
- Ids renumbered 101..104; category/published_at/source/source_url untouched.
- Bak written before overwrite; read-back assertion after write.
"""
import json
import os
import shutil

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SRC = os.path.join(BASE, "data", "news_2026-12-03_pm_en.json")
BAK = SRC + ".bak"

with open(SRC, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

# (old_id, new_id, title, summary, commentary)
SPECS = [
    (
        "20261203-102", "20261203-101",
        "NSA, CISA, and ONCD warn of AI risks to current encryption systems",
        "The NSA, CISA and ONCD warn that frontier AI models can solve the complex math underpinning today's encryption. A joint statement says there is no immediate, widespread threat, but the NSA urges national security systems to move to post-quantum cryptography as adversaries harvest encrypted data for later decryption. Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle back the guidance.",
        "For security teams, the meaningful change is from theoretical quantum risk to present-day AI math capability: the threat model now includes adversaries stockpiling ciphertext and decrypting it years later. That raises the value of migrating cryptography early for data with long confidentiality lives. The agencies' stress that there is no immediate widespread threat reads as a deliberate brake on panic, while eight cloud and model providers signing the same guidance shows where compliance attention sits. Anthropic's own finding involved a proposed signature scheme, not deployed internet encryption, a distinction the rumors blurred.",
    ),
    (
        "20261203-103", "20261203-102",
        "NVIDIA Open-Sources Kumo Engine to Train GNNs on Relational Databases",
        "NVIDIA open-sourced Kumo Engine under Apache 2.0, a Python and Rust engine that turns relational tables into an on-disk graph and samples time-correct neighborhoods from NVMe SSDs instead of RAM. On a 50-billion-node test graph, 2-hop retrieval took 5.3 seconds per million seeds versus 46.9 seconds for DuckDB 2.0.0. Training on a 111-million-node graph used 17 to 37 GiB of memory against about 166 GiB for in-memory PyG.",
        "The practical pitch here is cost and scale, not accuracy: Kumo trades a 0.67-point accuracy drop against PyG for roughly an order-of-magnitude memory reduction and faster neighborhood reads from disk. For teams whose enterprise data already lives in relational tables, that removes the usual flatten-into-features step and its manual joins. The time-correct sampling matters because it prevents future records leaking into training. Self-reported benchmarks and a narrow 0.67-point gap mean this is a workflow tradeoff to measure on your own graph, not a drop-in accuracy win.",
    ),
    (
        "20261203-104", "20261203-103",
        "Ai2 releases MolmoWeb 2 open visual web agents trained with reinforcement learning",
        "Ai2 released MolmoWeb 2, open visual web agents in 4B, 9B and 27B sizes fine-tuned from Qwen3.5, with weights, training data and code under Apache 2.0. The agents read browser screenshots and output the next action without needing a page's DOM. Ai2 reports 94.2% on WebVoyager and 75.3% on Online-Mind2Web for the 27B model, which needs 80 GB of GPU memory in BF16.",
        "Shipping training data and RL code alongside weights is the differentiator: teams can inspect and adapt the agent instead of treating it as a black-box API. Pixel-only input means it works on sites without clean accessibility trees, but it also ties the agent to a fixed 1280x720 viewport and coordinate clicks. Ai2's numbers are self-reported, and the 27B model's 80 GB BF16 footprint puts it out of reach for most single-GPU setups; the 4B and 9B variants are the practical entry point. WebTailBench2 shows open web agents still trail closed alternatives on harder tasks.",
    ),
    (
        "20261203-105", "20261203-104",
        "OpenAI reverses Cursor cutoff after new deal with SpaceX",
        "OpenAI reversed its plan to cut off Cursor's model access, announcing a new agreement with SpaceX that keeps OpenAI models in Grok Build, formerly Cursor. The deal expands access to Astra models for more developers and adds stronger protections on how outputs are used. OpenAI first announced the cutoff in August after SpaceX bought the coding product for $60 billion, then delayed it when November 12 arrived.",
        "The reversal shows access to frontier models has become a commercial asset neither side could afford to leave idle. OpenAI gets continued usage and tighter terms on how its outputs are used ahead of an IPO; SpaceX keeps a popular coding product fully supplied after paying $60 billion for it. For developers on Grok Build, the practical effect is continuity plus wider Astra access after months of uncertainty. The episode also shows how a model supply deal became a leverage point between two long-running rivals once one acquired the other's customer.",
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

shutil.copy2(SRC, BAK)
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
