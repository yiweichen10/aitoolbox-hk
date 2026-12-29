"""2026-12-29 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 2 kept, ids 101-102):
- 101 (The Verge, "Anthropic removes Claude feature that silently scanned
  your devices") DELETED. Same Umber Finch / 153 system queries / Claude
  Desktop device verification event as am 20261229-002 (The Decoder);
  no independent new fact, only different framing.
- 102 (The Decoder, OpenAI revenue priority ahead of 2027 IPO) KEPT -> 101.
  Verified against full The Decoder article and FT-derived coverage:
  Greg Brockman's internal note making top-line revenue the key metric,
  compute efficiency, first-half 2027 IPO target, $1.25 trillion valuation
  skepticism, executive departures. Distinct from 20261212-101 (November
  revenue targets missed): new internal metric shift and investor stance.
  Boilerplate "The article ... appeared first on The Decoder ." stripped.
- 103 (The Decoder, Microsoft SMAT bossless coding agents) KEPT -> 102.
  Verified against full Decoder lede plus arXiv:2612.34628-based coverage
  (ProgramBench 73.05% vs 64.14% 32-agent baseline, ~40% cheaper, GPT-6.2
  Sol, preprint). Distinct from am 20261229-001 Senior SWE-bench.
- 104 (MarkTechPost, Google DeepMind Gemini cryptanalysis safeguards on
  Carbon and Neon) DELETED. Same event as 20261228-001 (TechCrunch,
  guardrails on Gemini Carbon and Neon against breaking encryption);
  no independent new fact.
- Probe BEFORE write; read pristine candidates from .bak so reruns are
  idempotent; read-back assertion after write. Never copy2 over existing .bak
  (see 2026-12-04 incident).
"""
import json
import os
import shutil
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-29_pm_en.json")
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
        "20261229-102",
        "20261229-101",
        "OpenAI tells employees to prioritize revenue over user growth ahead of IPO",
        "President Greg Brockman told employees top-line revenue now outranks user numbers, linking the shift to compute efficiency that frees capacity for revenue-generating work, according to the Financial Times. OpenAI still targets an IPO in the first half of 2027, while investors question its proposed $1.25 trillion valuation and recent executive departures.",
        "Making top-line revenue the headline internal metric changes what product teams are rewarded for: conversion and pricing rather than weekly active users. That discipline matters when compute contracts are fixed costs and every idle GPU is a margin drag, but it also risks cutting exactly the free-tier capacity that feeds future demand. Investors skeptical of the $1.25 trillion valuation are effectively asking OpenAI to prove unit economics before listing, not just to rename its scoreboard.",
    ),
    (
        "20261229-103",
        "20261229-102",
        "Microsoft tests SMAT, letting AI coding agents recruit their own teammates",
        "Microsoft researchers tested SMAT, a setup where no agent leads and any agent can recruit a teammate when it spots a gap in a coding task. Using GPT-6.2 Sol, the flexible teams passed an average of 73 percent of tests versus 64 percent for fixed teams, and cost just over 40 percent less.",
        "Removing the orchestrator turns task division into a runtime decision rather than a fixed roster, which matters when a coding task reveals missing skills only after work starts. The FFmpeg example in the report shows the failure mode SMAT targets: a lead agent can leave an obvious gap unassigned while a fixed hierarchy waits for instructions. The result is still a preprint benchmark with one model family, so the 40 percent cost saving is evidence for conditional hiring, not proof that every swarm should run leaderless.",
    ),
]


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
