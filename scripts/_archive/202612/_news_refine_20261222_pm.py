"""2026-12-22 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 3 kept, ids renumbered 101-103):
- 101 (The Decoder, Anthropic Opus 5.6 prompting guide) KEPT -> 101. Verified
  full text: companion guide to Opus 5.6 launch (am 003 is the launch itself,
  this is the separate official prompting guide with measured results).
  Hard numbers: CLAUDE.md single-run test rules, ~8% faster from parallel slow
  commands (~15% with in-task reminder), 61,435 permission requests in one day
  by an internal agent team, max_tokens 128,000 / compaction 16,000 (64,000 at
  xhigh/max), 31/31 details in 5 runs, Fable 5.2 still top for agent teams.
  Distinct event from am 003 (launch/prices/benchmarks), no overlap in facts.
- 102 (The Verge, Meta Muse Network) KEPT -> 102. Verified full text + Meta
  official blog + Chinese media (announced Dec 21 by Alexandr Wang): personal
  Muse agents communicate/collaborate with family/friends/colleagues' Muses on
  shared goals over an encrypted channel, per-connection sharing control,
  shareable "spaces". Distinct from prior Muse items (image/video gen, India
  launch, Glimmer 1.5, Realtime Voice, Ember 1.1, glasses) — agent-to-agent
  networking, "Muse Network" 0 hits in history.
- 103 (MIT Tech Review, "AI in science: 5 existential questions, answered")
  DROPPED as FEATURE/EXPLAINER. WebFetch of full text confirms a long-form
  essay weaving 2025-2026 studies and philosophical debate across five
  questions, no single hard news event, summary truncated ("[...]").
  Per established explainer/feature deletion rule (12-04/12-12/12-13/12-21).
- 104 (The Decoder, Boris Cherny "software singularity") KEPT -> 103. Verified
  full text + Chinese media: nearly 100% of Anthropic's code now AI-written
  (low single-digit at Feb 2025 Claude Code launch, >80% 15 months later),
  Google ~75% in ~1.5 years, one product engineer = 10-100 engineers a few
  years ago (scoped to products, not model research), six-month roadmaps
  abandoned, March bug needed Opus 4.7 to catch. Not pure opinion — concrete
  verifiable internal metrics; "Cherny"/"singularity" 0 hits in history.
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
SRC = os.path.join(BASE, "data", "news_2026-12-22_pm_en.json")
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
        "20261222-101",
        "20261222-101",
        "Anthropic publishes prompting guide for Claude Opus 5.6",
        "Anthropic published a prompting guide for Claude Opus 5.6, which checks its work more often than Opus 5.5 and can waste time on small tasks. Adding rules to CLAUDE.md and a time target curbs repeat tests, while telling the model to run slow commands in parallel made it about 8 percent faster, or 15 percent with an in-task reminder. API users should set max_tokens to 128,000 for agentic coding.",
        "The guide reads like an acknowledgment that a more thorough model shifts cost from capability to control: Opus 5.6's extra self-checking raises reliability on large tasks but burns time and tokens on trivial ones, so Anthropic is handing users prompt-level knobs to manage the tradeoff. The 61,435 permission requests in a single internal agent-team case illustrates how quickly multi-agent systems can stall on deference rather than compute. Recommending Fable 5.2 for unattended multi-day agent fleets also draws a clear line between interactive coding and autonomous delegation, with price as the deciding factor.",
    ),
    (
        "20261222-102",
        "20261222-102",
        "Meta launches Muse Network so its Muse agents can talk to each other",
        "Meta launched Muse Network, which lets a user's personal Muse agent communicate and coordinate with Muses owned by family, friends and colleagues on shared tasks. Agents exchange information over an encrypted channel while each person keeps independent control of their own preferences and context, and customizable Muse spaces can now be shared with other users for joint shopping and event planning.",
        "Meta is turning its personal assistant into a social protocol, where the unit of coordination is agent-to-agent rather than human-to-human. The encrypted channel and selective sharing are the substantive part: an agent planning a week with a partner needs different context from one collaborating with a colleague, so per-connection disclosure is the only workable default. Making spaces shareable extends the same idea from background scheduling to persistent shared hubs. The real constraint is legibility: people have to see what their agent shared and with whom, or the convenience of background coordination becomes a privacy liability.",
    ),
    (
        "20261222-104",
        "20261222-103",
        "Claude Code creator Boris Cherny says the software singularity has arrived",
        "Claude Code creator Boris Cherny says AI writes nearly 100 percent of Anthropic's code, up from a low single-digit share at Claude Code's February 2025 launch and over 80 percent 15 months later, while Google's share reached three-quarters. In an essay declaring the software singularity has arrived, he says one product engineer now does the work of 10 to 100 engineers a few years ago.",
        "The figures are striking but scoped: the 10-to-100 multiplier covers products Anthropic builds for itself and customers, not frontier model research, and the near-100 percent share is self-reported. The more consequential claim is organizational, that roadmaps shrank from six months to one and then vanished, with effort moving from implementation to specifying what to build and how to test it. Cherny's own March incident, a bug that slipped past every check and needed Opus 4.7 to catch, is a reminder that higher output volume raises the bar on review.",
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
