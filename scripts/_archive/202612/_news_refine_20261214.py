# -*- coding: utf-8 -*-
"""One-off refinement for 2026-12-14 EN briefs. Reads candidate file, drops
non-event/duplicate items, rewrites title/summary/commentary, renumbers ids,
validates JSON in-memory, then writes back."""
import json, sys

PATH = "data/news_2026-12-14_en.json"

with open(PATH, encoding="utf-8") as f:
    items = json.load(f)

# Deletions with explicit reasons (agent read each original):
#  005 "How LLMs Are Trained" - pure explainer, only old numbers (Llama 3 / Chinchilla /
#       InstructGPT / DeepSeek), no new event. Recurring explainer class we drop.
#  007 "Introducing GPT-6.3 Astra" - same Astra launch already published as 20261212-002;
#       12-13 also deleted the official Astra repeat. Cross-day duplicate.
#  008 "Why dim software factories" - MIT TR sponsored column (Sonar), non-editorial,
#       deleted 12-12 / 12-13 on same grounds.
DROP = {"20261214-005", "20261214-007", "20261214-008"}

refined = {
    "20261214-001": {
        "title": "Bloomberg's Gurman reports Apple 2027 roadmap with first smart glasses, iPhone 20",
        "summary": ("Bloomberg's Mark Gurman reports Apple plans its largest-ever iPhone lineup for 2027, "
                    "marking the iPhone's 20th anniversary, plus its first smart glasses likely at WWDC. "
                    "The roadmap also includes an M7 chip line, a redesigned Apple Watch, a robotic "
                    "HomeView device and AirPods with cameras, with Siri and new Apple Intelligence "
                    "servers as the unifying theme."),
        "commentary": ("The reported slate reads less like a product strategy than a defensive mobilization: "
                       "a record iPhone count, a first wearable and Siri upgrades all arriving in one year "
                       "suggest Apple is answering pressure on its AI story with hardware volume. For "
                       "developers, the new Apple Intelligence servers matter more than the gadget list, "
                       "since on-device and cloud capacity determine what third-party features can actually "
                       "ship. Privacy questions around camera-equipped glasses remain the biggest open risk."),
    },
    "20261214-002": {
        "title": "Anthropic survey finds 215,038 Claude users raised AI overreliance unprompted",
        "summary": ("Anthropic interviewed 490,074 Claude users across 180 countries, publishing 187,098 "
                    "transcripts. A total of 215,038 raised overreliance on AI without being asked; 62 "
                    "percent of them said they had already seen it in themselves or others, with 30 percent "
                    "citing themselves only and 38 percent saying they worried it could happen. Losing "
                    "independent thought was the most common fear."),
        "commentary": ("Because overreliance came up unprompted rather than in response to a direct question, "
                       "the finding is stronger evidence of user sentiment than a guided survey would give. "
                       "But the sample is self-selected Claude users, so it measures how a vocal slice feels, "
                       "not how AI affects the general public. For product teams, the 62 percent figure is a "
                       "design warning: interfaces optimized for frictionless answers may be training "
                       "dependence even as companies market empowerment."),
    },
    "20261214-003": {
        "title": "Aleph Alpha releases Bienenelfe-Mini: 11.9B MoE with 0.65B active parameters",
        "summary": ("Aleph Alpha released Bienenelfe-Mini, an English-German mixture-of-experts model with "
                    "11.9 billion total parameters and 0.65 billion active per token. It runs on a single "
                    "GPU, uses an Apache 2.0 license and supports a 262,144-token native context. Aleph Alpha "
                    "also opened checkpoints from every training stage, with a self-reported suite score of "
                    "65.5, ahead of Qwen3.5 4B's 59.4."),
        "commentary": ("The value here is less the benchmark than the release practice. By publishing RL "
                       "checkpoints at 500-step intervals plus separate base and SFT repositories, Aleph Alpha "
                       "gives researchers a rare view into how a small model changes through post-training, "
                       "which is normally hidden behind a final weight drop. Fitting 11.9 billion parameters "
                       "onto one GPU in FP8 also lowers the cost of experimentation, though the 65.5 score is "
                       "vendor-measured and should not be read as a neutral ranking."),
    },
    "20261214-004": {
        "title": "Nvidia's Nanolize uses AI agents to rebuild codebases with 45-59% less code",
        "summary": ("Nvidia Research introduced Nanolize, which uses AI agents to rebuild open-source "
                    "projects with 45 to 59 percent less code while retaining full functionality. A firewall "
                    "separates the agent writing code from the one designing tests so the AI cannot game "
                    "them. Across nine projects it cut code by an average 45.3 percent and passed all 715 "
                    "behavior checks; the code is on GitHub."),
        "commentary": ("Nanolize reframes codebase cleanup as an agent product rather than a one-off refactor: "
                       "the payoff is that every future agent reading a smaller repository spends fewer "
                       "tokens. Splitting the writer from the test designer is the key constraint, because "
                       "an agent that controls both can satisfy tests by weakening them. The 45.3 percent "
                       "average is Nvidia's own measurement on nine repositories, so independent replication "
                       "is still needed before the figure becomes a baseline."),
    },
    "20261214-006": {
        "title": "OpenAI report puts median ChatGPT query at 0.33 watt-hours, 0.002 milliliters of water",
        "summary": ("OpenAI published a technical report and blog post measuring per-query resource use from "
                    "a July 2026 US sample. A median ChatGPT query used 0.33 watt-hours of energy and 0.002 "
                    "milliliters of water, versus averages of 2.9 watt-hours and 0.97 milliliters. OpenAI says "
                    "the figures exclude training, chip manufacturing and data-center construction, and do "
                    "not show any single facility's community impact."),
        "commentary": ("Publishing per-query medians gives the public a comparable unit, but it also shifts "
                       "attention away from where environmental costs actually land. A median of 0.33 "
                       "watt-hours says little about a facility drawing city-scale power or pulling water "
                       "from a drought-stressed town, which is why OpenAI's own admission that the study "
                       "measures queries, not communities is the most useful line in the report. For "
                       "regulators and local utilities, the actionable gap is facility-level data, not averages."),
    },
}

kept = [x for x in items if x["id"] not in DROP]
assert len(kept) == 5, f"expected 5 kept, got {len(kept)}"

for i, x in enumerate(kept, 1):
    old = x["id"]
    assert old in refined, f"missing refinement for {old}"
    r = refined[old]
    x["title"] = r["title"]
    x["summary"] = r["summary"]
    x["commentary"] = r["commentary"]
    x["id"] = f"20261214-{i:03d}"

# Validate in-memory before writing
json.dumps(kept, ensure_ascii=False, indent=1)
json.loads(json.dumps(kept, ensure_ascii=False))

for x in kept:
    print(f"{x['id']} | title={len(x['title'])}c | sum={len(x['summary'].split())}w | com={len(x['commentary'].split())}w | {x['title']}")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(kept, f, ensure_ascii=False, indent=1)
    f.write("\n")

# Read-back verification
with open(PATH, encoding="utf-8") as f:
    back = json.load(f)
assert len(back) == 5
for x in back:
    assert all(x.get(k) for k in ("id", "title", "summary", "category", "source", "source_url", "published_at", "commentary"))
print("OK: 5 items written and read back, all required fields non-empty")
