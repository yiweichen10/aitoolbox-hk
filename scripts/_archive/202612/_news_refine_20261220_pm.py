"""2026-12-20 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 2 kept, ids renumbered 101-102):
- 101 (The Verge OpenAI BSD) DROPPED as DUPLICATE of 103. Both report the same
  single event on Dec 19/20: OpenAI's internal model proving the weak form of
  the Birch and Swinnerton-Dyer conjecture. 101's summary is truncated ("[…]")
  and carries fewer hard facts; 103 (The Decoder) has the full specifics
  (weak form, 60+ years, Lean + natural-language proofs on GitHub, not peer
  reviewed, $1M Clay prize). Keep the fuller one per "same occurrence, one
  item; prefer the one with hard numbers". Not a cross-day dup of 20261213-101
  (that was the Riemann hypothesis / 12 manuscripts - a different conjecture).
- 102 (The Decoder, Neil Lawrence year-end interview) DROPPED as OPINION.
  Pure commentary/reflections with no hard news event, launch, funding or
  numbers ("abstract thinking now done by machines", "Situation Room complex",
  2027 wishes). Per established "pure statement/talking point" rule, delete.
- 103 (The Decoder OpenAI BSD) KEPT -> renumbered 101. Verified full text:
  internal AI model, weak BSD conjecture (the Millennium Prize version),
  unsolved 60+ years, Lean formalization + natural-language proof on GitHub,
  not peer-reviewed, one of seven Clay $1M problems. Scott Aaronson / Clay
  Institute caution noted in commentary.
- 104 (MarkTechPost Google Model Specializer) KEPT -> renumbered 102.
  Verified full text + arXiv 2612.25603: experimental agentic fine-tuning
  system, checks data / picks metrics / routes SFT vs prompt optimization,
  Auditor Agent vetoes ungrounded metrics, held-out gains in 76% of 50 core
  runs across 5 tasks, +11.7 pts open-weight / +7.5 pts API, simulation only.
  source_url "oogle-research-..." is the ORIGINAL and VALID URL (curl 200);
  the "corrected" google-... variant 404s, so source_url is left untouched.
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
SRC = os.path.join(BASE, "data", "news_2026-12-20_pm_en.json")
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
        "20261220-103",
        "20261220-101",
        "OpenAI claims internal model proved weak Birch and Swinnerton-Dyer conjecture",
        "OpenAI says an internal AI model produced a proof of the weak form of the Birch and Swinnerton-Dyer conjecture, one of seven Clay Institute Millennium Prize problems carrying a one million dollar prize and unsolved for over 60 years. It posted two versions on GitHub, a Lean formalization and a natural-language proof, but neither has been peer-reviewed.",
        "Formal verification and human understanding are different things, and this is the clearest test of the gap yet. A Lean formalization lets each logical step be machine-checked, which is why OpenAI led with it, but the Clay Institute's standing position is that a proof also needs broad acceptance from mathematicians who grasp the underlying ideas. Scott Aaronson's point is sharper: the immediate mathematical payoff may be small, and the durable artifact is an AI system that can produce such proofs. For research teams, the question is whether the natural-language proof survives independent scrutiny, which the GitHub posting enables.",
    ),
    (
        "20261220-104",
        "20261220-102",
        "Google Research unveils Model Specializer for agentic LLM fine-tuning",
        "Google Research introduced Model Specializer, an experimental agent that fine-tunes foundation models for a user's data through natural-language instructions. It checks data, selects metrics, and routes between supervised fine-tuning and prompt optimization, with an Auditor Agent vetoing results not backed by sandbox execution. Held-out performance improved in 76 percent of 50 simulated runs across five tasks, averaging 11.7 points on open-weight models and 7.5 on API models.",
        "The interesting part is the guardrail design, not the tuning. An Auditor Agent that vetoes metrics without execution receipts targets self-evaluation bias, the main reason agentic systems report gains that fail to reproduce. Routing between supervised fine-tuning and prompt optimization also admits tuning is not always right: keeping the untuned baseline when it wins is a discipline many auto-ML tools skip. The 76 percent figure comes from simulated runs on mostly biomedical tasks, so it is a research preview rather than a general benchmark. For teams without an ML group, the value is an explicit, auditable decision process.",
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
