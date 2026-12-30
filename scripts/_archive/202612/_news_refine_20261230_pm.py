"""2026-12-30 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (6 candidates -> 4 kept, ids 101-104):
- 101 (The Verge, "The year AI hacked it all") DELETED. Year-in-review
  long-form feature on AI safety auditors, not a single hard news event,
  with a truncated RSS summary. Consistent with prior explainer/feature
  rejection rule (e.g. 2026-12-04, 2026-12-12, 2026-12-28).
- 102 (The Decoder, Anthropic limits ZDR on Claude Opus 5.6) KEPT -> 101.
  Verified against full Decoder article and Anthropic "Covered Models"
  support page (30-day minimum retention, designated Dec 21 2026,
  surfaces API/Claude Code/Bedrock/Google Cloud/Foundry, EFS beta and
  Legacy ZDR exceptions). Boilerplate tail stripped.
- 103 (The Verge, Google removes Pixel Camera Coach) KEPT -> 102.
  Verified against full The Verge article (Jan 31 2027 removal from
  Pixel 10/11 Camera app, 30-day notice, "limited use" per Android
  Authority, second withdrawn Pixel 10 launch AI feature after Daily Hub).
- 104 (MarkTechPost, "What Is an Agent Harness?") DELETED. Generic
  explainer/guide with truncated RSS summary, no single hard event.
- 105 (MarkTechPost, Alibaba Qwen-Image-3.5) KEPT -> 103.
  Verified against full MarkTechPost article and Alibaba Model Studio
  docs (1,481 Arena single-image edit, up to 10 reference images,
  100+ round consistent_edit claim, $0.008 input / $0.012 1K output,
  hosted only, no public weights).
- 106 (The Decoder, Alphabet calls Gemini code theft "material") KEPT -> 104.
  Same underlying Dec 24-25 breach as am 20261230-004, BUT the Dec 30
  update adds independent new fact nodes: Alphabet Form 8-K Item 1.05
  "Material Cybersecurity Incidents" filing (Dec 29 local), FBI
  investigation reported by FT, and a person familiar saying the stolen
  code alone is unlikely to recreate either model while weights remain
  unconfirmed. Summary reframed strictly around the new regulatory and
  investigative development, not as a fresh breach announcement.
- Probe BEFORE write; read pristine candidates from .bak so reruns are
  idempotent; read-back assertion after write. Never copy2 over an
  existing .bak (see 2026-12-04 incident).
"""
import json
import os
import shutil
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-30_pm_en.json")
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
        "20261230-102",
        "20261230-101",
        "Anthropic limits Zero Data Retention for businesses using Claude Opus 5.6",
        "Anthropic now retains Claude Opus 5.6 prompts and outputs for at least 30 days by default, even for companies with Zero Data Retention agreements across the API, Claude Code, Bedrock, Google Cloud and Microsoft Foundry. Previously limited to Fable and Mythos, the policy supports cross-request detection of best-of-N jailbreaks and state-sponsored espionage. Consumers and Opus 5.5 users are unaffected.",
        "Treating retention as a safety instrument marks a concrete change in how frontier models are governed: single-request filtering cannot catch best-of-N probing, so safeguards now need a stored window of activity. The tradeoff lands hardest on regulated enterprises whose data-handling agreements promise no provider-side retention, which is why Anthropic offers Enterprise Frontier Safeguards with customer-held storage and keeps Legacy ZDR for approved internal use. Security review of prompts, not model training, is the stated boundary, but buyers must now verify contractual exceptions rather than assume ZDR follows the model.",
    ),
    (
        "20261230-103",
        "20261230-102",
        "Google removes Pixel Camera Coach AI feature from Pixel 10 and Pixel 11",
        "Google emailed Pixel 10 and Pixel 11 owners that Camera Coach will be automatically removed from the Pixel Camera app on January 31, 2027, leaving existing photos untouched. Launched with the Pixel 10 last year, the Gemini-powered feature offered on-screen shooting advice such as changing angles or removing distractions. Google cited 'limited use' to Android Authority; it is the second Pixel 10 launch AI feature retired after Daily Hub.",
        "Camera Coach shows how thin the moat is for consumer AI add-ons sitting on top of a capable camera pipeline: novelty drives launch coverage, but if users rarely open the tool, it becomes maintenance overhead rather than a reason to buy hardware. Removing it automatically with a 30-day notice keeps the installed base from carrying dead code, yet it also underscores the risk of anchoring a phone's marketing to AI features whose retention is unproven. On-device photography processing remains the durable layer here.",
    ),
    (
        "20261230-105",
        "20261230-103",
        "Alibaba Qwen Releases Qwen-Image-3.5 for 100+ Round Image Editing",
        "Alibaba's Qwen team released Qwen-Image-3.5, a hosted-only image generation and editing model available through QwenCloud and Model Studio with no public weights. It accepts up to 10 reference images, claims 100-plus consistent editing rounds via a consistent_edit flag, and scores 1,481 on Arena's single-image edit board. List pricing is $0.008 per input image plus $0.012 per 1K output.",
        "Closing the weights while selling cheap, stateful-feeling edits is a deliberate commercial shift from Qwen-Image-2.1's open research release. The practical constraint is in the API design: consistent_edit is off by default, cannot be combined with force_rgba, and keeps no edit history, so developers must pass each output back as the next reference and store results before the 24-hour URL expiry. That makes the advertised 100-round chain an integration workload, not just a model call, even at roughly one-fifth of rival median edit costs.",
    ),
    (
        "20261230-106",
        "20261230-104",
        "Alphabet discloses Gemini code theft as material cyber incident in SEC filing",
        "Alphabet filed a Form 8-K listing the December 24-25 theft of Gemini 4 Hydrogen and Carbon code under Item 1.05, material cybersecurity incidents. The Financial Times reported the FBI is investigating, and a person familiar with the matter said the stolen code alone would be difficult to use to recreate either model. Google has still not said whether model weights were taken.",
        "An Item 1.05 filing turns an engineering disclosure into a regulated materiality judgment, which carries disclosure obligations beyond a blog post and gives investors a concrete benchmark for how seriously to treat AI intellectual-property theft. The unresolved question is what 'code' covers: serving and inference code leaks architecture details, while weights would let an attacker deploy the model without Google's safeguards. Until that boundary is clarified, the FBI's involvement and the difficulty of reconstructing either model from code alone are the only hard anchors for assessing actual exposure.",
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
