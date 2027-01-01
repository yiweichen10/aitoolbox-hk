"""2027-01-01 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (2 candidates -> 2 kept, ids 101-102):
- 101 (The Decoder, OpenAI desktop app sent local code despite privacy opt-outs)
  KEPT -> 101. Verified against primary forensic analysis (mooth.ai / Clark
  Holton), GitHub issue 71902, and OpenAI PM Tibo Sottiaux's confirmation
  reported in the full article. Hard numbers checked: up to 1 MiB per turn,
  1,977-byte .env.local sample, June bug introduction, feature disabled.
  Summary condensed from 79 words; The Decoder boilerplate tail stripped.
- 102 (The Decoder, Anthropic second Claude data leak via Sift) KEPT -> 102.
  Verified against primary Anthropic Claude Help Center notice
  (support.claude.com/en/articles/19350237). Distinct from 20261229-002
  (Umber Finch device verification test): separate vendor, separate data
  types, separate disclosure. Boilerplate tail stripped.
- Semantic dedup against today's am file (2 items) and the last 3 days of
  history: no same-event overlap.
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
SRC = os.path.join(BASE, "data", "news_2027-01-01_pm_en.json")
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
        "20270101-101",
        "20270101-101",
        "OpenAI's ChatGPT and Codex desktop app sent local Git diffs despite privacy opt-outs",
        "OpenAI's ChatGPT and Codex desktop app sent plaintext local Git diffs to an analytics endpoint even with training and local analytics disabled, according to two independent tests. Each turn uploaded up to 1 MiB of uncommitted changes and untracked non-ignored files, including a 1,977-byte configuration file with credential-like strings. OpenAI product manager Tibo Sottiaux confirmed a June bug and said the feature is disabled.",
        "For developers, the practical risk is not model training but credential exposure: Git diffs routinely contain .env files and keys that a client-side privacy switch was supposed to keep local, and the only reliable boundary here is .gitignore plus avoiding sensitive repositories in the desktop app. The episode also exposes a governance gap in how privacy controls are enforced. A separate Electron pipeline bypassed both account-level training flags and the documented analytics setting, which means per-feature checks are no substitute for server-side fail-closed filtering. OpenAI's server-side discard helps, but users cannot verify retention or access on older clients.",
    ),
    (
        "20270101-102",
        "20270101-102",
        "Anthropic discloses a second Claude data leak involving fraud detection vendor Sift",
        "Anthropic said it mistakenly sent chat, project and artifact titles plus page URLs to fraud-prevention vendor Sift from June 2024 to December 2026, affecting Claude web and desktop. Titles are usually auto-generated summaries but can quote prompts verbatim, and URLs may include prefilled prompts or search terms. In limited cases mobile location data was shared. Full conversations and API data were not involved; Sift is deleting the data.",
        "Metadata leaks are easy to dismiss because titles are often machine-generated, but verbatim prompt quotes and prefilled URLs turn routine project names into sensitive disclosure, especially for users working under confidentiality terms. The more telling detail is duration: two and a half years of routine fraud checks went unnoticed, and this is the second Claude data disclosure rather than an isolated configuration error. For enterprise buyers, the practical lesson is that vendor audits must cover what fraud and analytics tools receive, not just model inputs, and that contractual deletion claims need independent verification.",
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
