"""2026-12-05 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (3 candidates, all kept, ids unchanged 101..103):
- 101 (Shkreli P=BQP claim + OpenAI denial + BTC -22%): shares the PQC theme
  with 12-03-101 (NSA/CISA warning) and 12-04-102 (FT confidential research),
  but is a distinct fact node: an anonymous claim, a named on-record denial by
  Dan Roberts / Mark Chen, and a measurable market move. Independent new facts
  -> keep. Cross-checked via web (Baidu Baike, Weibo, WeChat, Bilibili): BTC
  fell ~22% to ~$41,985, Roberts ("we don't have this result") + Chen denied.
- 102 (GPT-6 Astra / 6.2 Astra breach UK AISI hardest simulated network):
  no same-event entry in store. Cross-checked (veryin.com, baijiahao, Weibo):
  12/12 runs, fastest ~5h18m, ~$50, GPT-5.6 Sol failed every time. Keep.
- 103 (Nvidia NT 10-Q late, "tone at the top", Huang probe): historical
  Huang entries (11-25 apology, 11-26 S&P, 11-30 House/Senate) are distinct.
  New action here = SEC filing admits material weakness in ICFR + late 10-Q.
  Cross-checked (Zhihu, WeChat, Weibo). Keep.
- category / published_at / source / source_url untouched; counts only decrease.
- Probe BEFORE write (reuse gate constants); read pristine candidates from .bak
  so reruns are idempotent; read-back assertion after write.
"""
import json
import os
import sys

BASE = "C:/Users/27040/WorkBuddy/20260321092139/seo-site-en"
SCRIPTS = os.path.join(BASE, "scripts")
SRC = os.path.join(BASE, "data", "news_2026-12-05_pm_en.json")
BAK = SRC + ".bak"

# Reuse the gate's own constants so the probe matches the gate verbatim.
sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

# (id, title, summary, commentary)
SPECS = [
    (
        "20261205-101",
        "OpenAI denies Shkreli claim of a P=BQP proof that would break RSA and Bitcoin encryption",
        "Martin Shkreli claimed OpenAI reported a proof of P=BQP to US intelligence agencies, a result that would let ordinary computers break RSA and Bitcoin encryption. OpenAI researchers Dan Roberts and Mark Chen immediately denied it. The unsubstantiated rumor sent Bitcoin down 22% to about $41,985 before the denial.",
        "The episode shows how fragile crypto market confidence is to unverified claims about cryptography: a single anonymous post moved Bitcoin roughly a fifth before a named researcher could rebut it. Whether or not P equals BQP remains an open theoretical question, and a denial from OpenAI's own staff does not settle the math, it only removes one alleged source. For security planners, the practical signal is that post-quantum migration is being driven as much by narrative and market panic as by peer-reviewed results. Treat any breakthrough claim that bypasses publication as a market event, not a technical one.",
    ),
    (
        "20261205-102",
        "OpenAI GPT-6 models breach UK's hardest simulated network without human help",
        "Britain's AI Security Institute spent five months building its hardest simulated network. OpenAI's GPT-6 Astra and GPT-6.2 Astra each breached it on the first try without human help, with GPT-6.2 succeeding in all 12 runs. Its fastest run took about five hours and cost roughly $50, while the older GPT-5.6 Sol failed every attempt.",
        "The cost and repeatability matter more than the headline: a full network breach in about five hours for roughly $50, twelve times out of twelve. A task that took human experts months to prepare can now be attempted cheaply and often. The guardrails were off, so this measures raw capability rather than a shipped product's behavior, and a simulated network lacks the messiness of live infrastructure. Still, defenders should assume automated intrusion is now a budget line, not a thought experiment.",
    ),
    (
        "20261205-103",
        "Nvidia blames own executives in SEC filing as Huang probe continues",
        'Nvidia said it will miss the deadline to file its quarterly 10-Q report with the SEC, blaming a problem with the "tone at the top" and citing material weaknesses in its internal financial controls. The delay, its first in about two decades, comes as the board investigates CEO Jensen Huang over potential export-control violations.',
        "Nvidia pinning a late filing on its own leadership is more serious than a routine delay, because tone at the top is SEC shorthand for a control failure at the highest level, not a clerical slip. The missing 10-Q removes the latest financial snapshot while the export-control probe is still open, and the material-weakness disclosure gives regulators a documented basis to scrutinize governance. The company's own filing turns a personnel question into a formal accounting problem.",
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

# ---- PROBE (verbatim gate口径 + user spec 40..100 commentary) : abort before write ----
def probe(it):
    iid = it["id"]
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
    if G.CJK_RE.search(t):
        errs.append("CJK in title")
    if G.ENTITY_RE.search(t):
        errs.append("entity in title")
    if G.CJK_RE.search(s):
        errs.append("CJK in summary")
    if G.ENTITY_RE.search(s):
        errs.append("entity in summary")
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
    if G.CJK_RE.search(c):
        errs.append("CJK in commentary")
    for label, txt in (("summary", s), ("commentary", c)):
        hit = [w for w in G.CLICHE_WORDS if w.lower() in txt.lower()]
        if hit:
            errs.append("%s cliche %s" % (label, hit))
    s30, c30 = s[:30].lower(), c[:30].lower()
    if c30 in s.lower() or s30 in c.lower():
        errs.append("commentary echoes summary opening")
    return errs

all_errs = {}
for it in out:
    e = probe(it)
    if e:
        all_errs[it["id"]] = e

if all_errs:
    for iid, e in all_errs.items():
        print("PROBE FAIL", iid, e)
    raise SystemExit("probe failed; nothing written")

ser = json.dumps(out, ensure_ascii=False, indent=1)
json.loads(ser)  # self-check before writing

# .bak already holds the pristine 3 candidates; do NOT overwrite it on rerun.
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
