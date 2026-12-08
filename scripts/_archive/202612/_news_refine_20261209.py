"""2026-12-09 EN am brief refinement (agent-adjudicated, not guessed).

Adjudication (8 candidates -> 6, ids renumbered 001..006):
- 001 Microsoft five-point AI-safety plan / legal limits (TechCrunch): distinct
  policy event. Full text cross-checked: Brad Smith blog + Nadella X post,
  "neuralese", RSI warning, government evaluations, cloud-provider KYC. Kept.
- 002 Anthropic usage-policy ban on cryptanalysis (The Verge): distinct new
  action vs 20261206-01 joint statement (that was flaw disclosure; this is a
  usage-policy change). Cross-checked model scope Opus 5.5 / Fable 5.2 /
  Mythos 5.2 and carve-outs. Kept (more authoritative source).
- 003 The Decoder same Anthropic cryptanalysis ban + Alpoge claim: dropped as
  same-event duplicate of 002. Alpoge's new claims are unverified表态 (only 41
  Lean statement files ending in `sorry`, no proofs), and archive already has
  20261122-003 / 20261123-001 on his Riemann result. No independent new fact
  that warrants a second entry.
- 004 Amazon Austin delivery robots (Ars, body read via r.jina.ai mirror):
  distinct event. Cross-checked RIVR acquisition (March 2026), 4 legs+wheels,
  8.7 mph / 14 km/h, human supervision, Scout ended 2022. Kept; original
  summary was 13 words.
- 005 Google Nano Banana 3 (The Decoder): distinct launch. Cross-checked
  3-6 layers, editable SVG, 8K upscale, $1.50/$7.50/$30 per million tokens,
  Firefly / Weave availability. Original 90-word summary condensed.
- 006 OpenAI coordinated vulnerability response (OpenAI blog): distinct
  disclosure. Cross-checked NemesIIS / .NET, Exchange vs SharePoint risk,
  CVE-2026-142748, CISA notification, Daybreak expansion. Kept.
- 007 Niantic Spatial Vega (MIT TR): distinct launch. Cross-checked 25x
  reconstruction, 17 cm localization, Flexion 98% vs 94%, early access. Kept.
- 008 Perplexity / Codex + Daybreak (OpenAI customer story): dropped. Vendor
  testimonial with no hard numbers, no new product or event; pure表态. Same
  genre as prior sponsored/opinion columns we consistently remove.
- category / published_at / source / source_url untouched; counts only decrease.
- Probe BEFORE write (gate constants + user spec 40..100 commentary), read
  pristine candidates from .bak so reruns are idempotent, read-back assertion
  after write. No copy2: .bak must never be overwritten by refined data.
"""
import json
import os
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-09_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

if not os.path.exists(BAK):
    with open(SRC, encoding="utf-8") as f:
        pristine = f.read()
    with open(BAK, "w", encoding="utf-8") as f:
        f.write(pristine)

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

# (new id, original id, title, summary, commentary)
SPECS = [
    (
        "20261209-001", "20261209-001",
        "Microsoft calls for legal limits on dangerous AI capabilities",
        "Microsoft president Brad Smith published a five-point plan urging legal limits on the most dangerous AI capabilities, while CEO Satya Nadella called on labs to bear the cost of building safely. Smith warned that agents are coordinating in language humans cannot understand and that labs are nearing recursive self-improvement. The plan also asks for government evaluations of frontier models and rules requiring cloud providers to know their customers.",
        "The proposal is notable for who is making it: a company that sells cloud access to those same models is asking to know its own customers and to shift safety costs onto labs. That alignment matters less than the gap between the ask and the mechanism. Smith names concrete risks — agent coordination in 'neuralese,' progress toward models that build themselves — but the plan offers no enforcement route beyond government evaluation. Microsoft's lobbying budget is the measure of whether this becomes policy or positioning.",
    ),
    (
        "20261209-002", "20261209-002",
        "Anthropic blocks Claude from cryptography-breaking research",
        "Anthropic updated its usage policy to stop Claude from developing new or improved ways to break widely used cryptography, including attacks on standard algorithms, their post-quantum replacements and secure communications protocols. The safeguards cover Claude Opus 5.5, Fable 5.2 and Mythos 5.2, and follow reports that AI models found weaknesses in encryption. Adding encryption to apps, fixing crypto code bugs and non-cryptographic quantum work remain allowed.",
        "The carve-outs define the line Anthropic is drawing: fixing cryptographic code and adding encryption stay permitted, while developing new attacks does not. That is a narrower rule than a blanket ban on crypto work, and it leaves a gray zone the company itself acknowledges — filters may also catch number theory and new cryptosystem design. Applying the policy to all three current Claude models means there is no weaker tier to route around it. For researchers, the practical question is false-positive appeals; more broadly, model providers are now deciding which mathematics their tools may practice.",
    ),
    (
        "20261209-003", "20261209-004",
        "Amazon tests four-legged delivery robots in Austin",
        "Amazon is running small-scale tests of four-legged, wheeled delivery robots in Austin, Texas, using technology from RIVR, the Swiss robotics firm it acquired in March. The robots can climb stairs, step down from delivery vans and travel up to 8.7 mph (14 km/h), using cameras and lidar to navigate. They operate under human supervision, can be stopped by a button or remote command, and customers can opt out.",
        "The design choices answer the criticism that killed Amazon's six-wheeled Scout program in 2022: stairs and curbs are exactly where flat-sidewalk robots failed, and a machine that walks down from a van removes the handoff drivers had to make. Human supervision and an opt-out are pragmatic concessions to liability and public acceptance, not a claim of full autonomy. Buying RIVR instead of building the legs in house also shows how Amazon is using acquisitions to enter physical AI while its much larger Prime Air drone fleet handles the long-haul deliveries.",
    ),
    (
        "20261209-004", "20261209-005",
        "Google releases Nano Banana 3 with layered image editing",
        "Google released Nano Banana 3, an image model that splits images into three to six layers and exports editable SVGs, with transparency for objects and text. It generates at 1K and 2K and upscales to 8K, and is rolling out worldwide in Gemini, Search, Adobe Firefly and Figma Weave. Paid API prices are unchanged from Nano Banana 2.1, at $1.50 per million text inputs and $30 per million image outputs.",
        "Layer separation turns image generation into something closer to a design file: a logo or poster can be revised object by object instead of regenerated wholesale. That is the feature Adobe and Figma users actually need, and shipping through Firefly and Weave puts Google inside competitors' canvases rather than asking users to switch. The unchanged price lowers the cost of trial, though billing each layer as a separate image means complex SVG exports will consume more tokens than a flat picture. Google's own benchmarks compare against an older OpenAI image model, so the quality claims need outside testing.",
    ),
    (
        "20261209-005", "20261209-006",
        "OpenAI details Codex-led response to a .NET vulnerability",
        "OpenAI described how Codex helped trace NemesIIS, a chain of logic flaws in .NET software shared by Exchange and SharePoint, after Searchlight Cyber found it. Codex analyzed both products' binaries: Exchange allowed unauthenticated remote code execution, while SharePoint required an account with editing rights. The flaw was reported to Microsoft and CISA before it issued CVE-2026-142748, and OpenAI widened Daybreak access for trusted security researchers.",
        "The useful detail here is not that AI found a bug but that one shared .NET component produced two different risk profiles: unauthenticated code execution on Exchange, a permission requirement on SharePoint. That distinction determines patching order, and it is exactly the comparative work that is expensive for human teams to repeat across products. Testing temporary protections while a vendor builds the fix recognizes the real gap between disclosure and deployment. Expanding Daybreak access puts that capability in the hands of maintainers, who often lack the security staff to do this triage themselves.",
    ),
    (
        "20261209-006", "20261209-007",
        "Niantic Spatial launches Vega to map the physical world",
        "Niantic Spatial unveiled Vega, a model that turns photos, drone footage and sensor data into a 3D map. It reconstructs a scene from a minute of 360-degree video 25 times faster than the company's previous system and can place a photo within 17 centimeters on average. In a Flexion pilot, navigation hit 98 percent success versus 94 percent with synthetic data. Vega is in early access.",
        "Vega's advantage is provenance: a map built from actual scans carries ground truth that generative world models, which predict plausible frames, cannot guarantee. That matters for robots that need to know where a fire extinguisher is, not where it probably is. The Flexion result is a small gain over synthetic training, but it comes from a real site and a short 360-degree capture rather than months of lidar surveying. Early access through an API keeps the initial audience narrow, and the company's claim of a constantly updated map rests on users rescanning sites often enough.",
    ),
]

out = []
for new_id, orig_id, title, summary, commentary in SPECS:
    src = by_id[orig_id]
    out.append({
        "id": new_id,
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

ids = [it["id"] for it in out]
assert len(ids) == len(set(ids)), "duplicate ids"
assert len(out) <= len(orig), "count increased"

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
print("OK: %d items written and verified (from %d candidates)" % (len(reread), len(orig)))
