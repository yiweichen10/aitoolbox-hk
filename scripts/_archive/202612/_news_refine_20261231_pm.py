"""2026-12-31 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 3 kept, ids 101-103):
- 101 (The Decoder, Anthropic fends off hackers / Amodei security pledge) KEPT -> 101.
  Verified against full Decoder article + Reuters/Times of India/Chinese
  coverage of Amodei's X post. Distinct from 20261230-104 (Alphabet Form 8-K
  on Gemini code theft): different company and new fact node (Anthropic
  avoided this week's attacks, developer reallocation, January priority).
  Boilerplate tail stripped.
- 102 (MarkTechPost, "AI in 2027: What to Expect, and How We Got Here
  From 2020") DELETED. Verified full article: year-in-review plus 2027
  prediction guide assembling already-reported events, no single hard news
  event. Consistent with prior explainer/feature rejection rule
  (e.g. 2026-12-04, 2026-12-12, 2026-12-28).
- 103 (The Decoder, five US agencies name algorithms to replace first) KEPT -> 102.
  Verified against primary NSA "USG Follow-Up Joint Statement on Post-Quantum
  Cryptography" (Dec 30, 2026). Same underlying PQC threat arc as
  20261203-101 (Dec 2 statement), BUT a separate follow-up statement with
  independent new fact nodes: five agencies (ODNI added, NIST added),
  four named algorithm groups, P-384/P-521 carve-out, most-vulnerable
  tiering. Summary framed strictly as a Dec 30 follow-up, not a fresh warning.
- 104 (MarkTechPost, Alibaba Qwen-Audio-4) KEPT -> 103.
  Verified against full MarkTechPost article citing QwenCloud model pages
  and Artificial Analysis boards. Distinct new release from
  Qwen-Audio-3.1-Live covered on 2026-12-02.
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
SRC = os.path.join(BASE, "data", "news_2026-12-31_pm_en.json")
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
        "20261231-101",
        "20261231-101",
        "Anthropic says it avoided this week's attacks and will prioritize security in January",
        "CEO Dario Amodei confirmed attackers failed to compromise Anthropic this week, unlike Google, but said luck plays a role and its defenses need to get much stronger. Anthropic has moved some of its best developers into security roles over recent months and will intensify that shift in January. Amodei said a lead for democracies is pointless if models and IP can simply be stolen.",
        "The useful signal is not that Anthropic survived while Google did not, but that Amodei frames model-weight protection as a precondition for any capability lead. Pulling capabilities researchers onto defense treats security as an engineering problem requiring people who know the training stack, not a perimeter tooling purchase. For enterprise buyers, the admission that luck played a role warns against reading a clean incident report as proof of mature controls. The unresolved code-versus-weights question in Google's breach remains the real measure of exposure, and tying compute access to security standards would make that floor regulatory rather than voluntary.",
    ),
    (
        "20261231-103",
        "20261231-102",
        "Five US agencies name encryption algorithms companies should replace first",
        "In a December 30 follow-up to their December 2 statement, ODNI, ONCD, NSA, CISA and NIST named four algorithm groups for accelerated post-quantum migration: DSA, deprecated Diffie-Hellman groups such as IKE 22-24, pairing-based elliptic curves, and prime-field curves other than P-384 and P-521, including P-256 and Ed25519. The first three are rated most vulnerable and need immediate mitigation or compensating controls.",
        "The shift from a broad warning to a named migration list changes what compliance means: teams can audit TLS, VPN and signing configurations against a concrete inventory instead of guessing scope. The P-384 and P-521 exception offers an interim configuration target, but since P-256 and Ed25519 secure most internet connections, the practical timetable rests with browser, operating-system and VPN vendors rather than individual sites. Withholding the underlying mathematical findings limits exploitation risk, yet it also forces organizations to accept the agencies' severity ranking on trust, with no public technical basis for ordering their patch queues.",
    ),
    (
        "20261231-104",
        "20261231-103",
        "Alibaba Qwen releases Qwen-Audio-4 Live, ASR and TTS voice models",
        "Alibaba's Qwen team released three hosted speech models: Qwen-Audio-4-Live for full-duplex conversation at $0.039 per active minute, Qwen-Audio-4-ASR covering 153 languages, and Qwen-Audio-4-TTS covering 138 languages with separate voice and style control. Live accepts 64K input and is API-only with no downloadable weights. Artificial Analysis ranks TTS first on Provider Voice at 1,370 Elo.",
        "Packaging full-duplex conversation, transcription and synthesis in one API gives Qwen a broader surface than rivals selling live voice alone, and delegation modes let developers choose whether background reasoning runs on Alibaba's models or their own stack. The catch is commercial: all three are hosted-only, unlike Qwen's open-weight text releases, and background models are billed separately, so real session costs can exceed the headline $0.039 per active minute. Independent evidence is strongest for TTS, where 1,370 Elo nearly ties its predecessor's 1,366; Live's 5-of-6 full-duplex claim is self-reported.",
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
