"""2026-12-13 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 2 kept, ids renumbered 101..102):
- 101 (MarkTechPost "How LLMs Are Trained: A Step-by-Step Guide"): DROPPED.
  Educational tutorial/explainer walking through the 7-stage LLM training
  pipeline with Llama 3 / FineWeb / InstructGPT / DeepSeek as examples. No
  new product, model release, funding or dated news event -- confirmed by
  reading the full article. Per "如实少发不凑数" and the 2026-12-04 /
  2026-12-12 precedents (deleted The Verge explainers / culture essays),
  delete. Ids renumber: 102->101, 103->102.
- 102 (OpenAI 12 math manuscripts, extended Riemann proof): kept. Distinct
  fact node from history 20261122-003 (Anthropic/Alpöge Claude proof),
  20261123-001 (Lean community certification), 20261129-004 (Tao "Big Math")
  and 20261205-101 (Shkreli P=BQP denial) -- this is OpenAI's Dec 12 GitHub
  release plus professor Saha's critique and Sutherland's Lean checks, with
  independent new facts. Cross-checked The Decoder full text: 12 manuscripts,
  ~150-page extended Riemann proof, draws on two other AI papers (200+/100+
  pages), Saha's "psychedelic dream" quote, Sutherland used Claude Code to
  verify the Lean proofs (extended Riemann + several abc variants passed all
  tests; one statement failed a comparison over a support lemma). Title
  shortened from 120 chars; "appeared first on The Decoder" boilerplate removed.
- 103 (Stanford/Northeastern Agent Management Science): kept. Cross-checked
  the primary ASRI report (agent-sciences.org/blog/ams, dated Dec 1, 2026):
  35% swarm of independent agents -> 57% coupled prover alone -> 78% full
  system on 23 hardest ArXivMath problems; 4-agent proof teams + independent
  judge; near-3x cost figure is from The Decoder lede (candidate source) and
  retained as reported. No overlap with history. "appeared first on The
  Decoder" boilerplate removed.
- 104 (DeepMind AlphaFold Kinome): DROPPED. Same event as history
  20261211-006 ("DeepMind releases AlphaFold Kinome to map how cells send
  signals": AlphaFold 3, >150M predictions, six species) -- this MarkTechPost
  piece is a two-day-later follow-up with no independent new fact. Delete.
- category / published_at / source / source_url untouched; counts only decrease.
- Probe BEFORE write (reuse gate constants + user spec 40..100 commentary),
  read pristine candidates from .bak so reruns are idempotent, read-back
  assertion after write. .bak is created from pristine SRC only once;
  never copy2 over an existing .bak (see 2026-12-04 incident).
"""
import json
import os
import shutil
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-13_pm_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

# Idempotent backup: only from pristine SRC, never overwrite an existing .bak.
if not os.path.exists(BAK):
    shutil.copy2(SRC, BAK)

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

# (original_id, final_id, title, summary, commentary)
SPECS = [
    (
        "20261213-102",
        "20261213-101",
        "OpenAI releases 12 math manuscripts including 150-page extended Riemann hypothesis proof",
        "OpenAI released 12 math manuscripts, including a roughly 150-page proposed proof of the extended Riemann hypothesis. Math professor Abhishek Saha notes it draws heavily on two other AI-generated papers, over 200 and 100 pages, calling the proof unlike recognisable human mathematics. MIT mathematician Andrew Sutherland used Claude Code to independently check the Lean proofs; the extended Riemann proof and several abc conjecture variants passed every test he ran.",
        "Formal verification and human comprehension are drifting apart. Sutherland confirms the Lean statements check out but explicitly notes that matching them to the manuscripts' claims is a separate question, and Saha describes a proof no recognizable human mathematician could reproduce. For working mathematicians, a passed test is not the same as an understood result, echoing the Clay Institute's insistence on human review. The practical effect is a verification bottleneck: machines can emit proofs far faster than the community can certify that they mean what they appear to.",
    ),
    (
        "20261213-103",
        "20261213-102",
        "Stanford and Northeastern researchers apply management science to AI agent teams",
        "Stanford and Northeastern researchers proposed Agent Management Science, applying decades of management research to how AI agent teams are organized. In early tests on hard ArXivMath problems, a system built on management principles solved 78 percent, versus 35 percent for agents working alone. Reported by the Agent Sciences Research Initiative, the system cost nearly three times as much to run as a four-agent team.",
        "The result treats coordination as a design variable rather than an afterthought. Doubling success on hard math by restructuring agents around management principles suggests that how a team communicates and resolves disagreement matters as much as the model behind it. The cost caveat is the honest part: nearly three times the spend buys those gains, so the approach pays off only where accuracy outweighs inference budget. For practitioners, this reframes agent scaling as an organizational question, with clear roles, independent verification and backtracking beating a larger unstructured swarm.",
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
