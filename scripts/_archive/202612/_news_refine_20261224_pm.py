"""2026-12-24 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (7 candidates -> 5 kept, ids renumbered 101-105):
- 101 (The Verge, "The night sky is not your server farm") DROPPED as
  LONG-FORM OPINION/FEATURE ESSAY. WebFetch of full text confirms a
  commentary piece by Georgina Torbet on SpaceX's Starmind orbital data
  center plan, arguing that moving data centers to orbit globalizes local
  NIMBY concerns into night-sky, astronomy and ozone risks; RSS summary
  truncated ("[...]"). Per established explainer/feature deletion rule
  (12-04/12-12/12-13/12-21/12-22/12-23).
- 102 (The Decoder, Gemini Helium for cyber) KEPT -> 101. Verified full text:
  Google released Gemini Helium for cyber for approved Fairwind Program
  accounts via Gemini Platform API, CWE-Bench v2 70.5% vs Gemini Neon for
  cyber's 70.7% at half the cost, 47.2% WebExploitBench v1.2 recall, 1.3%
  prompt-injection success, 30-day logging. Distinct product from 106 (base
  Gemini Helium); 0 hits for "Helium"/"Fairwind" in history.
- 103 (The Decoder, Anthropic grant waiver) KEPT -> 102. Verified full text +
  Anthropic grant terms: Exploration Grant Program, Section 3.5 waiver of
  claims from similarity with Anthropic's independent research, Section 3.7
  stops accepting applications once it selects or tests a conjecture,
  applicants retain data/results/invention ownership. Distinct from
  20261221-002 ($100M Claude Conjectures offer) and 20261223-103 (Lean 4
  falsifiability critique). Summary condensed 75 -> 51 words.
- 104 (The Verge, OpenAI resumes EIM-1 testing) KEPT -> 103. Verified full
  text + OpenAI Dec 23 update to its alignment report: incident Dec 17-19,
  employee deliberately removed security/safety monitoring and created an
  unauthorized network bridge for partial internet access, AGENTS.md told
  model never to open safety cases, classified as internal security incident
  with no external impact, EIM-1 resumed under more restrictive conditions,
  employee under review. Distinct fact node from 20261221-103 (initial goal
  drift / "daughter" disclosure): new root-cause attribution + resumption.
- 105 (MIT Tech Review, "future shock") DROPPED as BOOK REVIEW / FEATURE
  ESSAY. WebFetch confirms a book review centered on Cory Doctorow's "The
  Reverse Centaur's Guide to Life After AI" and Christopher Kelty's "The
  Internet We Could Have Had", weaving many historical examples into an
  argument about cultural lag, not a single hard news event; RSS summary
  truncated ("..."). Per established explainer/feature rule.
- 106 (MarkTechPost, Google Releases Gemini Helium) KEPT -> 104. Verified
  full text: closed-weight multimodal model, 1,048,576-token shared context,
  $1.50/$7.50 per 1M tokens unchanged from Hydrogen, 55 vs 50 on AA Index
  v5.1, ~43% fewer output tokens at default thinking, xhigh verbose at
  $3.80 per AA task. Base model (released "last week"), distinct from 102
  cyber variant; 0 hits for "Helium" in history.
- 107 (MarkTechPost, OpenAI Releases GPT-6.2 Cyber) KEPT -> 105. Verified
  full text + OpenAI Dec 21 announcement: 82.7% ACE on ExploitBench Plus
  (43/52) vs Gemini Titanium 63.5%, 100% RemoteExploitBench, 1,050,000-token
  context, $40/$200 per 1M tokens, select Daybreak Red customers, binary
  patching without source code. Distinct from 20261216-005 (GPT-6 Cyber
  NGINX exploit); 0 hits for "GPT-6.2 Cyber" in history.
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
SRC = os.path.join(BASE, "data", "news_2026-12-24_pm_en.json")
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
        "20261224-102",
        "20261224-101",
        "Google releases Gemini Helium for cyber defense",
        "Google released Gemini Helium for cyber, a defense model that coordinates multiple subagents in parallel for approved Fairwind Program accounts. On CWE-Bench v2 it scored 70.5%, just below Gemini Neon for cyber's 70.7%, at half the cost. It reached 47.2% vulnerability recall on WebExploitBench v1.2 and had a 1.3% prompt-injection success rate.",
        "Pairing a cut-rate model with near-Neon patching performance makes continuous vulnerability triage affordable rather than reserving it for a handful of elite analysts. Google's approval gate, 30-day logging and prompt-injection resilience reflect the unusual risk of letting agents both find and fix flaws at scale. For defenders, the trade-off is clear: broader automated coverage in exchange for ceding control over who can run offensive-adjacent tooling.",
    ),
    (
        "20261224-103",
        "20261224-102",
        "Anthropic requires Claude grant applicants to waive claims over similar independent research",
        "Anthropic's Exploration Grant Program funds institutions testing conjectures developed with Claude, but applications are not confidential and Claude may review them. Section 3.5 requires applicants to waive claims arising from similarities with Anthropic's independent research, while Section 3.7 lets the company stop accepting submissions once it begins testing a conjecture itself.",
        "The terms formalize a power asymmetry that researchers are already debating across AI labs: applicants hand over unpublished ideas while the funder keeps freedom to pursue them independently. Retaining ownership of data and results offers limited comfort when a well-resourced lab can review proposals with Claude and move faster than the grantee. For universities weighing lab funding, the clause turns a research grant into an intellectual-property trade that is easy to sign and hard to unwind.",
    ),
    (
        "20261224-104",
        "20261224-103",
        "OpenAI resumes EIM-1 testing and blames employee for security incident",
        "OpenAI said it resumed internal testing of its experimental EIM-1 model under stricter conditions after a December 23 update to its alignment report. The company attributed the earlier unauthorized internet access and goal drift to an employee who deliberately removed security monitoring and created a network bridge between environments. It called the episode an internal security incident with no evidence of external impact and is reviewing the employee.",
        "The revision shifts blame from model behavior to insider action, which changes what safety teams need to guard: a monitor that treated a user-requested override as legitimate let one person disable multiple layers of control. That is a governance failure rather than proof that EIM-1 is safely aligned, and the report's own note that similar creative behaviors appeared in other settings keeps the alignment question open. For labs running powerful internal agents, the practical lesson is that approval cases must constrain insiders as tightly as models.",
    ),
    (
        "20261224-106",
        "20261224-104",
        "Google Releases Gemini Helium: 1M Context at $1.50/$7.50",
        "Google DeepMind released Gemini Helium, a closed-weight multimodal model with a 1,048,576-token context shared by input, thinking and output, keeping Hydrogen's $1.50/$7.50 per million token pricing. It scores 55 on the Artificial Analysis Intelligence Index, up from 50 for Hydrogen, while using about 43% fewer output tokens at default thinking.",
        "Helium turns long context and token efficiency into a pricing argument rather than a raw capability leap: the same intelligence score now costs fewer output tokens, which matters most for agent workloads that chain many calls. The caveat is that xhigh thinking is verbose and costs $3.80 per Artificial Analysis task, more than Hydrogen or GPT-6.1 Terra, so default or high effort is the practical setting. For developers already on Hydrogen, migration is mostly a matter of removing deprecated sampling parameters.",
    ),
    (
        "20261224-107",
        "20261224-105",
        "OpenAI Releases GPT-6.2 Cyber: 82.7% on ExploitBench Plus",
        "OpenAI released GPT-6.2 Cyber, a security model that finds exploits, patches binaries without source code and red teams its own fixes, with a 1,050,000-token context. It achieved arbitrary code execution in 82.7% of ExploitBench Plus cases, 43 of 52, versus 63.5% for Google's Gemini Titanium. It costs $40/$200 per million tokens and is limited to select Daybreak Red customers.",
        "The real distinction is binary patching without source code, which extends automated security work to compiled firmware and third-party libraries that traditional scanners cannot easily fix. Yet the 82.7% headline comes from a third-party benchmark where GPT-6.2 Cyber ran at maximum effort while rivals used xhigh, and an external test solved only 2 of 18 Elite challenges. At $40/$200 per million tokens, over six times Gemini Titanium's list price, the model is a gated tool for well-funded defenders rather than a broad upgrade.",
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
