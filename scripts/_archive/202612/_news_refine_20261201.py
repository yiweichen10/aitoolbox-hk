#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-01 EN 快讯提炼（人做判断，脚本只负责原子写盘）。

去重裁定：
- 删 20261201-005 / -008：与 -002 同为 11-30 那篇 OpenAI「People must remain in
  control of the future」博客（TechCrunch/The Decoder/官方一手三篇报道同一事件），
  留 -002（TechCrunch 含 perplexity 阈值、9 月暂停、无执法机制等最多独立硬事实）。
- 删 20261201-006：MIT TR「what now」评论，主体是 Riemann 证明（历史 11-22/23/27/29
  已多次报过）的专家表态 + 生物医药展望，无新硬事件 → 如实少发。
- 留 -001：与 11-30 CIRG 条目同簇但含新进展（Reuters 预告 Anthropic 后量子公告、
  泄露论文标题指向 module lattice 而非 RSA-2048、Coinbase CSO 判定无实用攻击）→
  标题以新事实领起。

探针前置：import check_news_quality_en.check_item 保证与门禁逐字同口径；越界即中止，
绝不写盘。写盘用 .raw.bak 幂等备份 + json.loads 读回校验。
"""
import json
import os
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from check_news_quality_en import check_item  # noqa: E402

DAY = "2026-12-01"
TARGET = os.path.join(ROOT, "data", f"news_{DAY}_en.json")
RAW_BAK = TARGET + ".raw.bak"

DROP = {"20261201-005", "20261201-006", "20261201-008"}

PATCH = {
    "20261201-001": {
        "title": "Anthropic post-quantum plan follows failed RSA-2048 crack rumor",
        "summary": (
            "Anthropic engineer Steve Weis linked to a bare Cryptography Incident Review "
            "Group site listing cryptographers from Stanford, MIT and IBM Research, prompting "
            "speculation the lab had cracked RSA-2048. A leaked paper title instead points to "
            "quantum algorithms on module lattices, which Coinbase's chief security officer "
            "said has no practical application. Reuters reports Anthropic will announce "
            "post-quantum encryption plans."
        ),
        "commentary": (
            "The episode shows how little it takes to move a security narrative: a bare website "
            "and one engineer's post were enough to send AI circles from 'RSA is broken' to a "
            "quantum-lattice paper with no near-term attack. For practitioners the actionable "
            "distinction is between a theoretical advance and an exploitable break, which the "
            "leaked title does not support. It also puts Anthropic in a familiar position: "
            "reacting to its own hype cycle while cryptographers argue that frontier models "
            "should be attacking cryptography before adversaries do."
        ),
    },
    "20261201-002": {
        "title": "OpenAI echoes Anthropic's call to pace AI, minus the details",
        "summary": (
            "Hours after Anthropic CEO Dario Amodei published legislative proposals for pacing "
            "frontier AI, Sam Altman and Greg Brockman called for evolving limits on how "
            "superintelligence surpasses people. They proposed perplexity as a capability "
            "threshold and disclosed pausing training on their most capable models in September "
            "at a real competitive cost, but offered no government role or enforcement mechanism."
        ),
        "commentary": (
            "The gap between the two posts is the real story. Amodei put legislative machinery "
            "and a six-week pretraining delay on the table; OpenAI matched the rhetoric with a "
            "metric its own chief scientist admits is hard to compare across labs and cannot see "
            "chain-of-thought gains. Proposing shared thresholds without a way to verify them "
            "leaves the cautious lab exposed. The September pause reads less like a precedent "
            "than a one-off response to concrete safety failures."
        ),
    },
    "20261201-003": {
        "title": "ChatGPT 6.2 Astra identifies artist behind 1808 Canadian sketchbook in 20 minutes",
        "summary": (
            "Historian Mark Humphries gave ChatGPT 6.2 Astra advance access and asked it to "
            "identify the artist behind an 1808 sketchbook of Great Lakes scenes. In 20 minutes "
            "the model traced a footnote in a 2014 PhD thesis on French revolution refugees to "
            "journals of the Vicomte de Chabot, whose diary confirmed he painted one of the "
            "images. Humphries said verification took him three working days."
        ),
        "commentary": (
            "The useful signal is the asymmetry: twenty minutes of model work against three days "
            "of human write-up. Cross-referencing a footnote in an unrelated French thesis is "
            "exactly the kind of connection that rewards machine search across digitized "
            "archives, but the interpretation still belongs to a historian. It suggests the "
            "first large gains in humanities research will come from retrieval that spans "
            "disciplines, not from models replacing judgment about what a find means."
        ),
    },
    "20261201-004": {
        "title": "SpaceXSI absorbs Cursor into Grok Build, retiring the brand it bought for $60 billion in August",
        "summary": (
            "SpaceXSI merged Cursor and its own coding tools under the Grok Build brand after "
            "buying Cursor for $60 billion in August. The rebuilt Agents Window loads faster with "
            "lower memory use and adds multiplayer Projects, hosted Apps and computer use on local "
            "or cloud machines. The terminal TUI supports Anthropic and Google models, with 10 GW "
            "of compute and a first Starmind satellite planned for 2027."
        ),
        "commentary": (
            "Absorbing a $60 billion acquisition into an existing brand within months is a costly "
            "way to bet on developer tooling, and the rewrite being done inside Grok Build itself "
            "is a pointed demonstration of the product. The more consequential detail is the TUI "
            "keeping Anthropic, Google and open models: a unified coding stack is being built on "
            "models the company does not control. Tying that to space-based compute in 2027 "
            "signals where the capital is going."
        ),
    },
    "20261201-007": {
        "title": "Netomi unlocks the agentic web for the enterprise",
        "summary": (
            "Netomi's Agentic Digital Experience Studio uses OpenAI models to reshape a brand's "
            "website as each visitor explores it, drawing on purchase history, session behavior "
            "and product availability. Its graph-structured world model can span millions of nodes "
            "and tens of millions of connections, mapping products, content and policies so the "
            "site can adapt in real time. GPT-Live adds spoken exchanges and OpenAI's Intelligent "
            "UI renders interactive elements."
        ),
        "commentary": (
            "This is a customer story, so treat the claims as a design description rather than "
            "measured results: no customer counts or conversion figures were published. Still, "
            "the architecture is a useful template. Pre-computing relationships between products "
            "and policies, then spending live inference only on what changed, is a pragmatic "
            "answer to the latency and cost limits of putting agents on public websites. It also "
            "shows OpenAI selling reasoning as infrastructure, not just a model."
        ),
    },
}


def main():
    items = json.load(open(TARGET, encoding="utf-8"))
    by_id = {it["id"]: it for it in items}

    # 只改标题/摘要/评注；category / published_at / source / source_url 一律不动
    for iid, patch in PATCH.items():
        it = by_id[iid]
        for f in ("title", "summary", "commentary"):
            it[f] = patch[f]

    kept = [it for it in items if it["id"] not in DROP]

    # ---- 探针前置（用门禁自己的 check_item，逐字同口径）----
    problems = []
    for it in kept:
        fails, warns = check_item(it, require_commentary=True)
        wc = lambda s: len((s or "").split())
        # 自设硬断言（门禁只 WARN 的项，这里按 prompt 硬规格收紧）
        if len(it["title"]) > 110:
            warns.append(f"title too long {len(it['title'])}")
        if not (40 <= wc(it["commentary"]) <= 100):
            warns.append(f"commentary words {wc(it['commentary'])} outside 40-100")
        if not (12 <= wc(it["summary"]) <= 70):
            warns.append(f"summary words {wc(it['summary'])} outside 12-70")
        if fails or warns:
            problems.append((it["id"], fails, warns, len(it["title"]),
                             wc(it["summary"]), wc(it["commentary"])))
    if problems:
        print("PROBE FAIL — 未写盘：")
        for iid, f, w, tl, sw, cw in problems:
            print(f"  {iid} title={tl} summary={sw} comm={cw}")
            for x in f:
                print("    ✗", x)
            for x in w:
                print("    !", x)
        sys.exit(1)

    print("PROBE OK — 全部条目通过门禁口径 + 自设硬断言")
    for it in kept:
        print(f"  {it['id']} title={len(it['title'])} "
              f"summary={len(it['summary'].split())} comm={len(it['commentary'].split())}")

    # id 重排（按当前 kept 顺序，即原候选顺序）
    for n, it in enumerate(kept, 1):
        it["id"] = f"20261201-{n:03d}"

    if not os.path.exists(RAW_BAK):
        shutil.copy2(TARGET, RAW_BAK)
        print(f"raw backup -> {RAW_BAK}")
    else:
        print(f"raw backup reused -> {RAW_BAK}")

    tmp = TARGET + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(kept, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, TARGET)

    # 写后读回校验
    back = json.load(open(TARGET, encoding="utf-8"))
    assert len(back) == len(kept), "写回条数不符"
    for a, b in zip(kept, back):
        for f in ("id", "title", "summary", "category", "source", "source_url",
                  "published_at", "commentary"):
            assert a[f] == b[f], f"写回字段不符: {a['id']} {f}"
    print(f"WRITE OK — {len(back)} 条写回校验通过")


if __name__ == "__main__":
    main()
