"""2026-12-08 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates, all kept, ids unchanged 101..104):
- 101 (Victor Gao interview, The Decoder): distinct published interview, no
  same-event entry in the am file (5 items) or last-three-days store. Full text
  cross-checked: Gao chairs the China Energy Security Institute, VP of Center
  for China and Globalization; open source as counter to US dominance; one
  unnamed European financial institution cut AI costs up to 90 percent; 10
  commandments for AI incl. ban on AI handling nuclear launch codes. Kept;
  title rewritten to who+what, summary condensed below the 70-word line.
- 102 (NYT sues SpaceX over Grok): distinct legal event. Cross-checked against
  The Verge full text + Reuters-derived reports: filed Monday in San Francisco
  federal court, verbatim/close-paraphrase claims, licensing market worth
  millions annually. Not a duplicate of any history NYT/AI suit. Kept.
- 103 (Inco AI $45M seed): distinct funding event. Cross-checked against
  TechCrunch full text: $45M led by B Capital/E14/Tectonic, ~6 months old,
  DFlash open-source framework from Liu's UCSD lab, ~4 trillion tokens/day.
  Kept.
- 104 (Suno Liner Notes / Human-authored badge): distinct product/transparency
  announcement. Cross-checked against The Decoder full text: private read-only
  Liner Notes, Human-authored badge, no disclosure of measurement method,
  follows YouTube payout cut and Tidal ban. Kept.
- category / published_at / source / source_url untouched; counts only decrease.
- Probe BEFORE write (reuse gate constants + user spec 40..100 commentary),
  read pristine candidates from .bak so reruns are idempotent, read-back
  assertion after write. No copy2: .bak must never be overwritten by refined
  data (see 2026-12-04 incident).
"""
import json
import os
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-08_pm_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

SPECS = [
    (
        "20261208-101",
        "Victor Gao urges Europe to counter US AI dominance with open-source models",
        "Victor Gao, chair of the China Energy Security Institute, told journalist Jacob Ward that open-source AI is the main counterweight to US dominance and that countries relying on closed foreign systems risk losing sovereignty. He cited a European financial institution that cut AI costs by up to 90 percent after switching to open models, and called for binding bans on AI handling nuclear launch codes.",
        "The sovereignty framing matters more than the specific numbers: it recasts the open-versus-closed model debate as a question of national control rather than raw capability. Even if the unnamed bank's 90 percent saving is unverified, the argument gives procurement teams a concrete reason to demand open-weight alternatives. The nuclear-launch-code proposal is the sharper ask, since it moves from procurement preference to a binding prohibition. Read together, the remarks show how open-source advocacy is being absorbed into state-level risk language, where technical choices are judged by who holds the switch.",
    ),
    (
        "20261208-102",
        "New York Times sues Elon Musk's SpaceX over Grok copyright infringement",
        "The New York Times sued SpaceX in a San Francisco federal court on Monday, alleging the company used its articles to train and run the Grok chatbot. The complaint says Grok reproduces verbatim extracts and closely paraphrases Times content, diverting web traffic and reducing subscription demand. The Times says a well-established licensing market generates millions annually, yet SpaceX sought no permission or payment.",
        "The Times is extending the same complaint it brought against OpenAI, Microsoft and Perplexity, but the defendant's name is the notable detail: the case targets SpaceX, the corporate entity now housing Grok, rather than a separate AI unit. That choice tests whether restructuring changes anything about training-data liability. The filing's emphasis on verbatim output, not just training, follows a theory courts have been weighing in parallel publisher suits. For newsrooms, the question is whether a demonstrated licensing market is enough to have chatbot answers treated as a substitute for the original article.",
    ),
    (
        "20261208-103",
        "Inco AI raises $45 million to speed up inference using AI agents",
        "Inco AI, a six-month-old Palo Alto startup, raised $45 million in seed funding led by B Capital, E14 and Tectonic. It runs customers' AI workloads on its own servers and uses agents to tune speculative decoding built on DFlash, a free open-source framework from co-founder Zhijian Liu's UC San Diego lab. Inco says it serves about four trillion tokens a day.",
        "The funding backs a bet that the scarce resource in inference is not the model but the engineering around it. Speculative decoding is public research, and DFlash is free, so Inco's defensible layer is the tuning it applies while serving real workloads. That makes the four-trillion-token figure the more interesting claim: it signals scale, but it also means buying and idling expensive chips. Selling some capacity at a discount to smooth utilization is a familiar cloud-economics problem, and the open research base means competitors can copy the technique faster than Inco can build a proprietary moat.",
    ),
    (
        "20261208-104",
        "Suno adds human-effort labels to AI music but won't explain how it measures creativity",
        "Suno is rolling out Liner Notes, private read-only links showing how much human effort went into a track, which users choose to share with platforms or collaborators. Tracks meeting a verifiable minimum of human creativity can earn a Human-authored badge. Suno does not explain how it measures that contribution. The move follows YouTube removing fully AI-generated tracks from Music and Premium payouts and Tidal banning them outright.",
        "A badge certifying human effort only helps if the standard is legible to the platforms deciding payouts, and Suno published the label without the measurement. That leaves distributors judging the claim on trust or their own detection. The sequencing is telling: YouTube and Tidal moved on monetization first, and Suno responded with a signal rather than disputing the premise. For artists, sharing is optional and private; for platforms, an unaudited badge solves little. What counts as a verifiable minimum stays undefined.",
    ),
]

out = []
for iid, title, summary, commentary in SPECS:
    src = by_id[iid]
    out.append({
        "id": iid,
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
