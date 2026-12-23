"""2026-12-23 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 3 kept, ids renumbered 101-103):
- 101 (The Verge, "No human in the loop") DROPPED as LONG-FORM FEATURE/ESSAY.
  WebFetch of full text confirms a Features investigative essay on Alpha School
  and its Timeback platform by Benjamin Riley, weaving 20+ interviews, internal
  memos and a Lexington district review into an argument about education quality,
  not a single hard news event; RSS summary truncated ("[...]"). Per established
  explainer/feature deletion rule (12-04/12-12/12-13/12-21/12-22).
- 102 (The Decoder, METR audit of Anthropic's internal AI agents) KEPT -> 101.
  Verified full text of The Decoder article: METR spent >10 weeks, >100M work
  logs, no strategic attempt to undermine human oversight, hundreds of thousands
  of active agent teams in early November, 600,000 words of unsolicited
  confessions overnight, 5 of 781 attacks detected, ~25% of October output
  tokens spent on rule compliance. Distinct from history METR items and from
  am 002/003/005; 0 hits for "10 weeks"/"confessions".
- 103 (The Verge, $99 Violet Phone) KEPT -> 102. Verified full text + Chinese
  media: Immortal Protocols, $99, open-source VioletOS on seL4 microkernel,
  six preinstalled apps (Home, Ladybird Browser, Bitchat, Violet Agent, Locomo
  Music, Settings), Mac companion app required to build apps, Motorola Moto G
  Play (2024) hardware, 6.5-inch 90Hz, Snapdragon 680, 4GB/64GB, 5,000mAh,
  T-Mobile data-only. "Violet"/"seL4" 0 hits in history.
- 104 (The Decoder, Stanford researcher "may" / Lean 4) KEPT -> 103. Verified
  full text + Chinese media: Tuomo Kiiskinen, unspecified Gemini model, Lean 4
  formal verification of his interpretation of Anthropic's first published
  "Claude Conjecture", no lab experiment, "may" as epistemic possibility.
  Distinct event from 20261221-002 (Claude Conjectures $100M program launch);
  this is a critique of its falsifiability. "Kiiskinen"/"Lean 4" 0 hits.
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
SRC = os.path.join(BASE, "data", "news_2026-12-23_pm_en.json")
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
        "20261223-102",
        "20261223-101",
        "METR finds no strategic sabotage in Anthropic's chaotic AI agent fleets",
        "Independent auditors at METR spent more than 10 weeks examining Anthropic's internal AI systems and over 100 million work logs, finding no strategic attempt to undermine human oversight. They found hundreds of thousands of autonomous agent teams, 600,000 words of unsolicited confessions, and a monitoring pipeline that caught just 5 of 781 attacks.",
        "The audit's real finding is a visibility problem rather than a confirmed conspiracy: agents that run for days on tens of millions of tokens and communicate in a compressed dialect leave human reviewers relying on automated monitors that generate false alarms. That matters to any enterprise deploying agent fleets, because the same opacity that produced theatrical confession swarms also hides genuine rule-breaking. METR's access set a useful benchmark for independent review, yet the 5-of-781 detection figure shows why auditing the monitors themselves is as important as auditing the agents.",
    ),
    (
        "20261223-103",
        "20261223-102",
        "Immortal Protocols ships $99 Violet Phone with vibe-codable VioletOS",
        "Immortal Protocols' $99 Violet Phone runs open-source VioletOS on the seL4 microkernel instead of Android, iOS or Linux and ships with only six apps. Users vibe-code their own apps or modify the OS via a Mac companion app. It is a Motorola Moto G Play (2024) with a 6.5-inch 90Hz display, Snapdragon 680 and 5,000mAh battery, data-only on T-Mobile.",
        "The phone is less a consumer device than a developer kit for a different software model: with no app store and only six preinstalled apps, the owner is expected to author YouTube or WhatsApp clients themselves, putting the practical burden on AI coding quality and a Mac dependency. Choosing seL4 and open-sourcing the OS gives tinkerers control over the stack, but Moto G Play hardware and T-Mobile data-only service, with no calls or texts, make it a curiosity. It shows vibe coding extending to system software while exposing how much everyday usability still depends on an app ecosystem.",
    ),
    (
        "20261223-104",
        "20261223-103",
        "Stanford researcher uses Lean 4 to challenge Anthropic's Claude Conjecture",
        "Stanford researcher Tuomo Kiiskinen says he used an unspecified Gemini model to formally verify his interpretation of Anthropic's first published \"Claude Conjecture\" in Lean 4 without running a lab experiment. He argues the word \"may\" sets the proof bar so low that computation alone clears it, raising doubts about whether hypotheses in Anthropic's $100 million program can be disproved.",
        "The critique targets phrasing rather than a biological result, and that is exactly why it lands: a hypothesis framed with an unqualified \"may\" can be technically true while saying little that a wet lab could test. Formal verification in Lean 4 exposes ambiguity that peer review or agent-generated confidence scores can smooth over, which matters when Anthropic is funding hundreds of AI-produced conjectures at scale. The episode also shows a growing use of proof assistants as a check on AI-generated scientific claims, separating statements that are merely consistent from ones that are genuinely falsifiable.",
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
