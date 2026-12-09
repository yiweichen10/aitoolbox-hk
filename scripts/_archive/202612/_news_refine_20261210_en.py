"""2026-12-10 EN news refinement (agent-judged facts, no API).

Discipline: probe first (reuse gate constants verbatim), then .raw.bak backup,
then write, then read-back verification. Original ids are used in probe errors.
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

DAY = "2026-12-10"
IDDAY = DAY.replace("-", "")
TARGET = os.path.join(ROOT, "data", f"news_{DAY}_en.json")
BACKUP = TARGET + ".raw.bak"

# 004 = X/Cloudflare crypto vagueposting (social-media dispute, no independent
#       AI event; underlying crypto weakness already filed earlier).
# 007 = MIT TR progress check on an April-2025 report (analysis, no new event).
DROP = {"20261210-004", "20261210-007"}

PATCH = {
    "20261210-001": {
        "title": "Nikita Bier launches Foil to separate legitimate AI agents from fraud bots",
        "summary": (
            "Foil, a startup co-founded by former X product chief Nikita Bier and "
            "ex-Plaid fraud head Alan Meier, launched Foil Detection and Foil Agent "
            "Browser. The tools aim to distinguish fraudulent bots from legitimate AI "
            "agents, with the browser routing agent traffic through specialized network "
            "connections to keep automated tasks uninterrupted."
        ),
        "commentary": (
            "Foil enters a crowded field where human-verification vendors and browser "
            "infrastructure providers are converging on agent commerce. The founders' fraud "
            "and identity backgrounds give the launch credibility, but the company has "
            "published no pricing, customers or detection results, so both products remain "
            "claims rather than demonstrated capability. The more consequential design "
            "choice is treating compliant agents as first-class traffic instead of blocking "
            "automation wholesale, a stance that differs sharply from the bot-filtering "
            "default most web platforms still use."
        ),
    },
    "20261210-002": {
        "title": "US charges three over $2.5B Nvidia chip smuggling scheme to China",
        "summary": (
            "A US indictment charged Shuwei Shao, Yih-Shyan Liaw and Ruei-Tsang Chang with "
            "diverting about $2.5 billion in Supermicro servers holding Nvidia B200 and H200 "
            "GPUs to China. Unsealed texts allege former Megaspeed executive Alice Huang "
            "sped deliveries; she is not charged. The scheme used dummy servers with swapped "
            "labels and a 100-person operation; each defendant faces up to 30 years."
        ),
        "commentary": (
            "The case converts a long-running export-control investigation into a criminal "
            "conspiracy with named operators and courtroom evidence. For chipmakers and "
            "vendors, the dummy-server detail is the sharpest warning: checks tied to declared "
            "storage sites can be defeated by physical replicas, so verification has to follow "
            "serial numbers into the actual supply chain. It also shows how one well-connected "
            "intermediary could redirect billions in hardware; leaving the alleged middleman "
            "and the buyer uncharged raises questions about the reach of the prosecution."
        ),
    },
    "20261210-003": {
        "title": "OpenAI textGrain watermark loses accuracy on lightly edited GPT-5.4 text",
        "summary": (
            "OpenAI's textGrain watermark is detected in about 90% of unedited GPT-5.4 "
            "samples, but detection falls to 47.26% after randomly deleting 20% of words and "
            "to 80.37% after replacing about 6% with synonyms. In the same test, DeepMind's "
            "SynthID-Text reached 43.45% under deletion and TextSeal 38.78%. OpenAI released "
            "the code under Apache 2.0 and says detection strength trades off against "
            "response quality."
        ),
        "commentary": (
            "A watermark that survives clean text but collapses after casual editing is of "
            "little use to the institutions now being asked to label AI writing. The numbers "
            "also resist simple ranking: textGrain beats the alternatives under word deletion "
            "yet cannot be compared with them across every design goal. The Apache 2.0 release "
            "makes that trade-off auditable, which matters more than the headline accuracy "
            "rate. For regulators, the practical lesson is that detection claims need "
            "edit-resistance benchmarks rather than clean-sample scores."
        ),
    },
    "20261210-005": {
        "title": "OpenAI adds violence warnings and 24-hour account pauses with Moonshot",
        "summary": (
            "OpenAI and violence-prevention group Moonshot introduced in-chat warnings, "
            "conversation endings and temporary 24-hour account pauses for ChatGPT users "
            "showing persistent interest in violence. OpenAI estimates 60% of accounts "
            "flagged for expert review would have been caught earlier by the measures; in "
            "rollout testing, accounts with the protections sent 43% fewer messages indicating "
            "potential harm to others. The interventions are expanding gradually."
        ),
        "commentary": (
            "The 43% reduction is the first public number attached to OpenAI's escalation "
            "path, and it shifts the safety debate from model refusals to product design. A "
            "24-hour pause sits between a warning and permanent deactivation, but it also "
            "hands an automated system real power over account access. The figure comes from a "
            "controlled comparison whose size is not published, so it should be read as "
            "directional. Bringing an outside violence-prevention group into the design adds "
            "scrutiny that model-policy changes alone do not get."
        ),
    },
    "20261210-006": {
        "title": "OpenAI Astra finds 9.3% drag cut in Mazda CX-5 simulation",
        "summary": (
            "OpenAI and Mazda used Astra in Codex to design a crash can that absorbed nearly "
            "twice the energy of a rectangular blank at the same peak force. Four teams of "
            "four agents found a CX-5 design with an estimated 9.3% lower drag; a front-panel "
            "redesign cut local pressure deficit 12.8% in about 24 hours. A surrogate trained "
            "on 400 simulations cut drag prediction error to 0.95%."
        ),
        "commentary": (
            "This case study is unusually specific, and its most useful result is a failure: "
            "improving airflow at the nose increased total drag because the wake shifted "
            "rearward. That is a direct argument for coordinating agents across a whole "
            "vehicle rather than optimizing parts in isolation. The surrogate results show "
            "where the bottleneck moves next; once designs can be generated freely, prediction "
            "accuracy and the risk of agents exploiting a model's errors become the limiting "
            "factors. Simulated gains here are search results, not validated hardware."
        ),
    },
    "20261210-008": {
        "title": "Meta ships Muse Ember 1.1 at 30% lower price for agent subtasks",
        "summary": (
            "Meta released Muse Ember 1.1, its smallest Muse model, priced at $0.07 per "
            "million input tokens and $0.35 output, down 30% from Ember 1.0, with the "
            "long-prompt surcharge removed. The hosted-only model scores 41 on the Artificial "
            "Analysis Intelligence Index, up from 36, and 54.0 on Terminal-Bench 4.1-AA versus "
            "33.3 for Claude Haiku 5.5. It has a 1M-token context and 512K output limit."
        ),
        "commentary": (
            "Ember 1.1 is priced as a high-volume worker, not a flagship, and the benchmark "
            "spread shows the trade-off: it leads on agentic and terminal tasks while trailing "
            "Claude Haiku 5.5 on FrontierCode. Removing the long-prompt surcharge may matter "
            "more for subagent workloads than the headline rate cut, because repeated "
            "long-context calls are where costs compound. The reported 24% hallucination rate "
            "is the counterweight; cheaper, more willing answers increase the verification "
            "burden on whoever supervises the agent."
        ),
    },
}


def probe(items):
    """Gate-verbatim checks + prompt-level word floors. Abort before any write."""
    errs = []
    for it in items:
        iid = it["id"]  # original id, before renumber
        t, s, c = it["title"], it["summary"], it["commentary"]
        if not t or len(t) > 110 or CJK_RE.search(t) or ENTITY_RE.search(t):
            errs.append(f"{iid} title invalid: {t!r}")
        if t and t[-1] in TRAIL_PUNCT:
            errs.append(f"{iid} title trailing punct")
        sw, cw = _word_count(s), _word_count(c)
        if not (12 <= sw <= MAX_SUMMARY_WORDS):
            errs.append(f"{iid} summary words {sw} out of 12..{MAX_SUMMARY_WORDS}")
        if not (40 <= cw <= MAX_COMMENTARY_WORDS):
            errs.append(f"{iid} commentary words {cw} out of 40..{MAX_COMMENTARY_WORDS}")
        for fld, val in (("summary", s), ("commentary", c)):
            if CJK_RE.search(val) or ENTITY_RE.search(val):
                errs.append(f"{iid} {fld} CJK/entity residue")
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
