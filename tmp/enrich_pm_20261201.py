import json, shutil, os

P = "data/news_2026-12-01_pm_en.json"
BAK = P + ".bak"

with open(P, "r", encoding="utf-8") as f:
    items = json.load(f)

by_id = {x["id"]: x for x in items}

# --- 1. 语义去重：删除 20261201-103（与早间 001 同一 Anthropic 密码学事件的重复定调）---
DROP = {"20261201-103"}
kept = [x for x in items if x["id"] not in DROP]

# --- 2. 逐条提炼 title / summary / commentary（category、published_at、source、source_url 一律不动）---
enrich = {
    "20261201-101": {
        "title": "Valve cancels February 2027 Steam Next Fest over submission surge",
        "summary": "Valve canceled the Steam Next Fest planned for February 2027, citing a substantial increase in games and related content. It said routine reviews, normally three to five working days, have stretched to weeks and that first-time developers face even longer waits. The company will use the time to improve its build review process and add staff.",
        "commentary": "Next Fest is the industry's main discovery window for unreleased games, so removing an edition has a real cost for small studios that rely on demo traffic. Valve frames the cause as volume rather than quality, but the flood of AI-assisted submissions is what turned a manageable queue into a backlog. Choosing to hire reviewers instead of accelerating with automated screening is a pragmatic, if slow, answer to a problem the platform helped create.",
    },
    "20261201-102": {
        "title": "OpenAI research chief halted AI work on cryptography, cites internet risk",
        "summary": "Unreleased Anthropic Claude models attacked a 14-year-old math problem underlying lattice cryptography, the scheme expected to resist quantum computers. The approach is not practical today, but OpenAI research chief Mark Chen told staff in November to stop applying company AI to cryptography, warning a breakthrough could melt the internet by breaking authentication and encryption.",
        "commentary": "Two frontier labs restricting the same line of work says more than any safety pledge: cryptanalysis is now treated as a capability with systemic downside, not a benchmark. Anthropic publishing the papers while stressing no real-world impact is a bid to defuse a panic it helped start. For security teams the actionable point is that lattice assumptions still hold; for labs, the interesting question is how long voluntary restraint survives competitive pressure.",
    },
    "20261201-104": {
        "title": "India leads Soket's $27M round after VCs balked at its AI model ambitions",
        "summary": "Soket AI raised $27 million in a seed round led by India's government-backed IndiaAI Mission, with Bajaj Finserv among private investors. The Bengaluru startup, about 20 people, had spent two years seeking venture backing for a foundation model. It is now in talks for a round above $200 million and aims to build a trillion-parameter model in 2027.",
        "commentary": "The funding structure is the story: roughly $21 million of the round is compute and storage rather than cash, and the lead is a state mission, not a venture firm. That tells you how capital-intensive a sovereign foundation model has become and why private investors stepped back. Betting on auditable math and long reasoning for Indian languages is a narrower wedge than general-purpose chat, which is the more credible path for a small team.",
    },
    "20261201-105": {
        "title": "AI rollup startup Aries Global lands $500M from General Catalyst",
        "summary": "Aries Global, which buys established B2B software companies and overhauls them with AI, secured $500 million in non-dilutive growth funding from General Catalyst. Founded two years ago by former private-equity partners and Snowflake executives, it targets public sector, financial services and healthcare software, has closed more than ten deals and plans larger acquisitions.",
        "commentary": "Non-dilutive growth capital is a good fit for a rollup: returns come from improving acquired products, so there is no need to hand over equity before the model works. The thesis is that mature B2B software with existing customers is a faster route to AI revenue than building a product from scratch. The open question is integration, since a dozen acquisitions is where most rollups start to strain, and bigger deals magnify that workload.",
    },
    "20261201-106": {
        "title": "DoorDash cuts LLM search costs 98% with decoupled MCP gateway",
        "summary": "DoorDash Decoupled Search Grounding moves web search out of the model API and behind a shared MCP gateway, letting teams swap retrieval providers without changing the model. In production it matched native search accuracy while cutting search cost from $7.90 to $0.110 per 1,000 queries. A separate long-tail workload dropped from $10.37 to $0.11.",
        "commentary": "The useful idea is separating retrieval from reasoning so each can be optimized and priced on its own terms. A shared MCP gateway also makes the search provider replaceable, which is leverage when per-query costs swing this much. The 98 percent figure covers the search layer only, not the model tokens that consume the results, so it is not a total bill. Teams running agents at volume should read it as a ceiling on one line item.",
    },
    "20261201-107": {
        "title": "Claude-BugHunter bundles 85 bug bounty skills for Claude Code",
        "summary": "Claude-BugHunter is an open-source skill bundle giving Claude Code 85 bug bounty and external red-team skills, 16 slash commands and a scope-enforcing engine. It adds a 7-Question validation gate built from disclosed HackerOne reports. The project aims to keep automated security testing inside an authorized scope while cutting the setup work for each engagement.",
        "commentary": "Packaging red-team playbooks as installable skills lowers the barrier to running an agent against a target, but the guardrails matter more than the count of skills. A scope-enforcing engine and a validation gate address the two failure modes that make automated security testing risky: straying outside authorization and reporting noise. Anchoring the questions to disclosed HackerOne reports is a sensible source of hard-won procedure, though it makes the bundle a starting point rather than a replacement for a tester.",
    },
}

# 应用提炼，保持其余字段原样
for x in kept:
    e = enrich[x["id"]]
    x["title"] = e["title"]
    x["summary"] = e["summary"]
    x["commentary"] = e["commentary"]

# 重排 id：仍从 101 起连续
for i, x in enumerate(kept):
    x["id"] = "20261201-%03d" % (101 + i)

# 写前备份 + 写后读回校验
shutil.copyfile(P, BAK)
with open(P, "w", encoding="utf-8") as f:
    json.dump(kept, f, ensure_ascii=False, indent=1)
    f.write("\n")

with open(P, "r", encoding="utf-8") as f:
    back = json.load(f)
assert back == kept, "写后读回不一致"
assert len(back) == 6, "条数应为 6，实际 %d" % len(back)

print("OK: 写后读回一致，条数 =", len(back))
for x in back:
    print(x["id"], "| sum_words=", len(x["summary"].split()),
          "| com_words=", len(x["commentary"].split()),
          "| title_len=", len(x["title"]), "|", x["title"])
