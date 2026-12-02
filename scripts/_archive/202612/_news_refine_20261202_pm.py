#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-02 EN 快讯晚间增量(--slot pm)提炼（人做判断，脚本只负责原子写盘）。

去重裁定：
- 删 20261202-101：The Verge "Will Congress hunt Jensen Huang for sport?" 是纯观点/
  表态文，主体是对国会质询 Jensen Huang 的评论。与 11-30 早间 -002
  "Jensen Huang to face closed-door House questioning and public Senate hearing"
  是同一事件的延续表态，无独立新事实；标题本身是带问号的评论句 → 删，如实少发。
- 留 20261202-102(TabPFN-4) → 重排 101：Prior Labs 发布，官方博客 + MarkTechPost
  双源核对 10M rows / 1M ceiling / 1,560 Elo / 38 min / API / 2027 open weights 全对。
- 留 20261202-103(CellGemma) → 重排 102：Google DeepMind 发布，官方博客 + MarkTechPost
  双源核对 Gemma 4 E4B / Apache 2.0 / 564M cell states / 32 splits / 18GB VRAM 全对。

探针前置：import check_news_quality_en.check_item 与门禁逐字同口径；越界即中止，绝不写盘。
写盘用 .raw.bak 幂等备份 + json.loads 读回逐字段校验。
"""
import json
import os
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from check_news_quality_en import check_item  # noqa: E402

DAY = "2026-12-02"
TARGET = os.path.join(ROOT, "data", f"news_{DAY}_pm_en.json")
RAW_BAK = TARGET + ".raw.bak"

DROP = {"20261202-101"}

PATCH = {
    "20261202-102": {
        "title": "Prior Labs releases TabPFN-4 with 10M-row tabular context",
        "summary": (
            "Prior Labs released TabPFN-4, a tabular foundation model that takes up to 10 million "
            "rows as context in a single forward pass without per-dataset training, ten times the "
            "1M-row ceiling of TabPFN-3.5. It ranks first on BeyondArena tables above 100,000 rows "
            "at 1,560 Elo. The model is live through the Prior Labs API, with open weights planned "
            "for 2027."
        ),
        "commentary": (
            "The pitch is aimed at teams who currently reach for gradient-boosted trees on large "
            "tables: no per-dataset training loop and no tuning. The 38-minute run at 10M rows is "
            "measured on a single workstation GPU, but it is self-reported with one estimator "
            "scaled by the default count, so treat the 100x speedup claim as a preview rather than "
            "a benchmark. API-only access until 2027 also means sensitive data stays with the "
            "vendor, a real constraint for regulated users."
        ),
    },
    "20261202-103": {
        "title": "Google DeepMind Releases CellGemma, an Open Model for Cell Drug Response",
        "summary": (
            "Google DeepMind released CellGemma, an Apache 2.0 model built on Gemma 4 E4B that "
            "predicts how human cells respond to drugs, cytokines and CRISPR edits. Trained on "
            "more than 564 million cell states, it beats a mean-shift baseline on all 32 held-out "
            "splits and needs about 18 GB of VRAM in bf16 on a single workstation GPU."
        ),
        "commentary": (
            "This matters for wet labs because the model runs on one workstation GPU rather than "
            "a compute cluster, putting virtual screening within reach of groups without cloud "
            "budgets. The honest caveat is the comparison: the only published baseline is a "
            "mean-shift average, and the paper reports no head-to-head numbers against Arc State "
            "or C2S-Scale, so the 32-split sweep shows signal extraction, not superiority. The CAR "
            "T result is a lab proof-of-concept on thyroid cancer lines, not a clinical finding."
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
        # 自设硬断言（按 prompt 规格收紧：评注 40-100、摘要 12-70、标题<=110）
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

    # id 重排（pm 档从 101 起连续，删 101 后 102→101、103→102）
    for n, it in enumerate(kept, 101):
        it["id"] = f"{DAY.replace('-', '')}-{n:03d}"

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
