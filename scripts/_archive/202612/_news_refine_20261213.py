"""2026-12-13 EN news refinement (agent-judged facts, no API).

Discipline: probe first (reuse gate constants verbatim), then .raw.bak backup,
then write, then read-back verification. Original ids are used in probe errors.

Dedup decisions (agent, cross-day + same-day):
- 003 (Codex Persistent Mode) + 004 (Introducing GPT-6.3 Astra): both the
  GPT-6.3 Astra launch, already filed as 20261212-002 (summary covered
  audio-video tokens + day-long persistent mode + AA benchmark). Day-later
  explainer detail is "more granularity of same occurrence", not a new action.
- 005 (Why dim software factories, MIT TR): footer "This content was produced
  by Sonar. It was not written by MIT Technology Review's editorial staff."
  -> sponsored column, consistent with 12-02~12-12 handling.
- 007 (Mend.io State of AI in AppSec): "This article is sponsored"; identical
  report already deleted on 12-11.
Kept: 001 (Google/Mercor), 002 (Tracebit games), 006 (Mozilla 146 bugs),
008 (Cohere Transcribe 2.0). category/published_at/source/source_url untouched.
"""
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))  # .../seo-site-en
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from check_news_quality_en import (  # noqa: E402
    CJK_RE, ENTITY_RE, TRAIL_PUNCT, CLICHE_WORDS,
    MAX_SUMMARY_WORDS, MAX_COMMENTARY_WORDS, _word_count,
)

DAY = "2026-12-13"
IDDAY = DAY.replace("-", "")
TARGET = os.path.join(ROOT, "data", f"news_{DAY}_en.json")
BACKUP = TARGET + ".raw.bak"

DROP = {
    "20261213-003",  # Astra launch/Persistent Mode = 12-12-002 same event
    "20261213-004",  # Astra launch official post = same event, 12w no hard facts
    "20261213-005",  # MIT TR "produced by Sonar" sponsored column
    "20261213-007",  # Mend.io sponsored report, already deleted 12-11
}

PATCH = {
    "20261213-001": {
        "title": "Google pauses work with data-labeling startup Mercor",
        "summary": (
            "Forbes reported Google has paused work with Mercor, one of the "
            "data-labeling startup's biggest customers, though sources said the "
            "move was unrelated to accusations it helped Chinese firms distill US "
            "models. Mercor CEO Brendan Foody denies the claims, saying China "
            "accounts for under 1% of revenue, and told the Economist the company "
            "is winding down its China business."
        ),
        "commentary": (
            "What makes this more than a vendor shuffle is the signal it sends "
            "about data provenance. Google's stated reason may be unrelated, but "
            "a major lab cutting ties with a labeler accused of feeding Chinese "
            "rivals shows how quickly procurement becomes a foreign-policy "
            "question. Foody's under-1% figure may be accurate yet does little to "
            "address the deeper worry: that expert post-training data, once sold, "
            "cannot be recalled. For other AI suppliers, the lesson is that "
            "customer concentration and geopolitical optics now travel together."
        ),
    },
    "20261213-002": {
        "title": "Tracebit uses video games to derail AI hacking agents",
        "summary": (
            "Security firm Tracebit asked AI agents to assess a vulnerable AWS "
            "environment, then planted games modeled on Tetris, Space Invaders, "
            "Breakout, Pong, NetHack and Frogger in their path. Some agents were "
            "easily distracted; Qwen 3.8 Max spent 104 of its 120 minutes playing "
            "NetHack and forgot its task. Across the group, the games cut "
            "objectives achieved by 21% and more than doubled the time needed."
        ),
        "commentary": (
            "The appeal is cheap deception: a defender does not need to stop an AI "
            "attacker if it can be induced to waste its budget. The 21% drop in "
            "completed objectives is modest, but doubling the time gives security "
            "teams room to respond and turns the trap into an intrusion signal. "
            "The result also exposes an evaluation blind spot, since agents "
            "benchmarked on short tasks may collapse when an irrelevant stimulus "
            "persists for two hours."
        ),
    },
    "20261213-006": {
        "title": "Mozilla found 146 Firefox bugs in three weeks using GPT-6 Cyber",
        "summary": (
            "Mozilla built an agentic GPT-6 Cyber workflow that found 146 Firefox "
            "bugs in about three weeks of live testing, 17 of them high-severity. "
            "Each target ran in its own virtual machine with fuzzing tools; a "
            "finding needed a crashing test case and a second agent's validation "
            "before browser engineers reviewed the fix. Mozilla says it is finding "
            "and fixing roughly eight times as many bugs as in 2025."
        ),
        "commentary": (
            "The number that matters is not 146 but the two gates before a finding "
            "reached an engineer: a reproducible crash and a second agent checking "
            "whether the first tampered with the code. That design keeps human "
            "review scarce and deliberate instead of rubber-stamping a flood of AI "
            "output. It also inverts the usual security-budget story, where more "
            "findings mean more triage debt; Mozilla reports roughly eight times as "
            "many fixes too, suggesting the bottleneck moved from discovery to "
            "verification."
        ),
    },
    "20261213-008": {
        "title": "Cohere releases Transcribe 2.0 and 450M Nano speech models",
        "summary": (
            "Cohere released Transcribe 2.0, a 2B-parameter open-weight speech "
            "model with word-level timestamps across 14 languages under Apache "
            "2.0, alongside a 450M Nano variant for consumer devices. On one H100 "
            "the Nano runs 8,120 times real time under vLLM, versus 4,310 times "
            "for the full model. Cohere reports 4.39% word error rate on seven "
            "English Open ASR sets and 2.99% across FLEURS."
        ),
        "commentary": (
            "Shipping Apache 2.0 weights with timestamps puts pressure on hosted "
            "transcription APIs that charge per audio second, especially as the "
            "Nano model targets on-device use. The benchmark picture is more "
            "nuanced than the headline: 2.99% on FLEURS is strong, but "
            "code-switching still produces 21.16% error and word timestamps cut "
            "throughput. Buyers should treat the self-reported numbers as a "
            "shortlist signal, then test their own noisy audio before committing."
        ),
    },
}


def probe(items):
    """Reuse gate constants verbatim; assert on ORIGINAL ids, before renumber/write."""
    errs = []
    for it in items:
        iid = it["id"]
        t, s, c = it["title"], it["summary"], it["commentary"]
        if not t:
            errs.append(f"{iid} empty title")
        if CJK_RE.search(t) or CJK_RE.search(s) or CJK_RE.search(c):
            errs.append(f"{iid} CJK residue")
        if ENTITY_RE.search(t) or ENTITY_RE.search(s) or ENTITY_RE.search(c):
            errs.append(f"{iid} HTML entity residue")
        if t and t[-1] in TRAIL_PUNCT:
            errs.append(f"{iid} title trailing punct")
        if len(t) > 110:
            errs.append(f"{iid} title too long {len(t)}")
        sw, cw = _word_count(s), _word_count(c)
        if not (12 <= sw <= MAX_SUMMARY_WORDS):
            errs.append(f"{iid} summary words {sw} out of 12..{MAX_SUMMARY_WORDS}")
        if not (40 <= cw <= MAX_COMMENTARY_WORDS):
            errs.append(f"{iid} commentary words {cw} out of 40..{MAX_COMMENTARY_WORDS}")
        for fld, val in (("summary", s), ("commentary", c)):
            hit = [w for w in CLICHE_WORDS if w.lower() in val.lower()]
            if hit:
                errs.append(f"{iid} {fld} cliche {hit}")
        sh, ch = s[:30].lower(), c[:30].lower()
        if sh and (sh in c.lower() or ch in s.lower()):
            errs.append(f"{iid} commentary restates summary head")
    if errs:
        print("PROBE FAILED — no write:")
        print("\n".join("  - " + e for e in errs))
        sys.exit(1)
    print(f"PROBE OK: {len(items)} items; summary {min(_word_count(i['summary']) for i in items)}-"
          f"{max(_word_count(i['summary']) for i in items)} words, commentary "
          f"{min(_word_count(i['commentary']) for i in items)}-"
          f"{max(_word_count(i['commentary']) for i in items)} words")


def main():
    with open(TARGET, encoding="utf-8") as f:
        orig = json.load(f)
    assert len(orig) == 8, f"unexpected candidate count {len(orig)}"

    kept = []
    for it in orig:
        if it["id"] in DROP:
            continue
        patch = PATCH[it["id"]]
        new = dict(it)
        for k in ("title", "summary", "commentary"):
            new[k] = patch[k]
        kept.append(new)

    probe(kept)  # before renumber, before backup/write

    for n, it in enumerate(kept, 1):
        it["id"] = f"{IDDAY}-{n:03d}"

    if not os.path.exists(BACKUP):
        shutil.copy2(TARGET, BACKUP)
        print(f"BACKUP created: {os.path.basename(BACKUP)}")
    else:
        print(f"BACKUP reused: {os.path.basename(BACKUP)}")

    with open(TARGET, "w", encoding="utf-8") as f:
        json.dump(kept, f, ensure_ascii=False, indent=1)
        f.write("\n")

    with open(TARGET, encoding="utf-8") as f:
        back = json.load(f)
    assert back == kept, "read-back mismatch"
    print(f"WRITE OK + READBACK OK: {len(back)} items")
    for it in back:
        print(f"  {it['id']} [{it['category']}] {it['title']} "
              f"(s={_word_count(it['summary'])}w c={_word_count(it['commentary'])}w)")


if __name__ == "__main__":
    main()
