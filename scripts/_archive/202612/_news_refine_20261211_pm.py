"""2026-12-11 EN pm brief refinement (agent-adjudicated, not guessed).

Adjudication (4 candidates -> 4 kept, ids unchanged 101..104):
- 101 (Chamberlain/MyQ ToS reversal, The Verge): distinct event, not in am
  file or last-3-day history. Cross-checked against The Verge full text:
  edited Jan 6 MyQ ToS now says CG does not own user content; AI training
  on videos is opt-in with opt-out anytime; originally sought a
  "perpetual, irrevocable, freely sublicensable, freely transferable" right.
  Kept.
- 102 (Instinct own app ahead of WhatsApp removal, TechCrunch): distinct
  from 12-08-001 (Instinct x DoorDash delivery partnership) -- this is the
  WhatsApp crackdown + RCS/own-app pivot. Cross-checked TechCrunch: agent
  removed from WhatsApp Dec 14 except Europe/Brazil/Turkey; RCS launched in
  US; Android app + iOS test; Twin raised >$9M; Muse 35M downloads/6.9M DAU;
  UK CMA opened probe. Kept.
- 103 (Sakana AI AutoSim, MarkTechPost): distinct research release.
  Cross-checked MarkTechPost + paper: open-source, coding agents write
  physics simulators from data, lowest final-step error on 9 of 20 datasets
  vs ShinkaEvolve 6 / DISCO 3; Apache 2.0. Kept.
- 104 (Nvidia stock gives back Huang bump, TechCrunch): distinct market
  event from 12-08-002 (secret Beijing deal) and am 002 (compliance plan).
  Cross-checked TechCrunch: closed $125.57, down 5.5%, ~4 cents above
  pre-Nov-23 level; ~$1T rally vanished; Nscale pauses WV data center. Kept.
- category / published_at / source / source_url untouched; counts unchanged.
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
SRC = os.path.join(BASE, "data", "news_2026-12-11_pm_en.json")
BAK = SRC + ".bak"

sys.path.insert(0, SCRIPTS)
import check_news_quality_en as G

# Idempotent backup: only from pristine SRC, never overwrite an existing .bak.
if not os.path.exists(BAK):
    shutil.copy2(SRC, BAK)

with open(BAK, encoding="utf-8") as f:
    orig = json.load(f)
by_id = {it["id"]: it for it in orig}

SPECS = [
    (
        "20261211-101",
        "Chamberlain revises MyQ terms, says it does not own your data",
        "Chamberlain Group edited its MyQ Terms of Service effective January 6 after public backlash, removing a clause that had granted it a perpetual, irrevocable, freely sublicensable license to customer content. The revised terms say users retain all ownership rights in their content and that AI training on home camera videos is opt-in, changeable any time in the myQ app. Customers can also turn off video search and event descriptions.",
        "For MyQ owners, the reversal restores a property right that should never have been in doubt: footage of your own home stays yours. The episode shows how terms-of-service drafting has become a de facto AI data pipeline, with training rights buried in legal text rather than presented as a choice. Opt-in is the right default, but the burden now shifts to Chamberlain to make that control visible inside the app, not just on paper. Regulators watching connected-camera data now have a clear precedent for how training rights must be presented.",
    ),
    (
        "20261211-102",
        "Instinct launches own app and RCS access as WhatsApp removes its agent",
        "Meta will remove Instinct's AI agent from WhatsApp on December 14 in most markets, though it stays in Europe, Brazil and Turkey where regulators blocked the change. Instinct this week launched on RCS in the United States and shipped an Android app plus an early-access iOS test; the agent is also on Telegram and Signal. Rival Twin, which has raised over 9 million dollars, was also told to leave WhatsApp.",
        "Distribution, not model quality, is the real battleground for consumer agents. Instinct's pivot to RCS, Android and iOS within days of Meta's cutoff shows how quickly a useful assistant must become platform-independent when one messaging giant can revoke access. The regional carve-outs matter too: regulators in Europe and Brazil have already forced WhatsApp to allow rivals, so the same app now faces different rules by geography. For users, the practical lesson is that agent access is fragile; reach across platforms is now a feature.",
    ),
    (
        "20261211-103",
        "Sakana AI AutoSim Turns Physical Data Into Executable Simulation Code",
        "Sakana AI released AutoSim, an open-source system where coding agents write physics simulators from observed data and return editable executable code instead of neural-network weights. On 20 physical datasets it posted the lowest final-step error on 9, ahead of ShinkaEvolve's 6 and DISCO's 3, though ShinkaEvolve led at shorter horizons. Searches run CPU-only, taking a median 10 hours on 8 cores and about 90 million tokens.",
        "AutoSim's value is not a leaderboard win but the form of its output: a simulator whose equations and assumptions stay readable, runnable and editable by a scientist. Black-box neural surrogates may fit better in some settings, but they cannot be audited or reasoned about, which limits their use in scientific work. Trading some short-horizon accuracy for inspectable code is a deliberate trade-off. CPU-only searches also lower the entry barrier, letting teams without GPU clusters experiment with programmatic regression.",
    ),
    (
        "20261211-104",
        "Nvidia stock erases the rally from Huang's return",
        "Nvidia closed Thursday at 125 dollars and 57 cents, down 5.5 percent and four cents above its level before Jensen Huang returned as CEO on November 23. The rally that added nearly one trillion dollars in market value after his reinstatement has all but vanished in under three weeks. A Wednesday filing flagged export-rule fines, and neocloud partner Nscale will pause a major West Virginia data center over financing.",
        "Markets price expectations, not personalities, and this round trip shows how thin the Huang premium was. A near-trillion-dollar rally built on a leadership change could not survive renewed export-rule risk and funding stress at the neoclouds that buy Nvidia's chips. For investors, the more useful signal is the chain: if partners like Nscale cannot finance data centers, chip demand assumptions weaken regardless of who runs the company. The three-week reversal is a reminder that sentiment driven by a single executive is not a durable valuation floor.",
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
