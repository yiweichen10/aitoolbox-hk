# -*- coding: utf-8 -*-
"""Append-only update to automation memory for article #263 run."""
import os

MEM = r"C:\Users\27040\WorkBuddy\20260321092139\seo-site-en\.workbuddy-ai\memory\automations\5d9eccfb-6053-4b6f-9d24-13792e03ab05\memory.md"

entry = """
2026-12-22: Added article #263 comparing form builder pricing (Tally vs Typeform vs Jotform vs Google Forms). TOPIC COLLISION CAUGHT: original 4th vendor was Fillout, but existing best-ai-survey-tools-2026 (Typeform AI vs Fillout AI vs Jotform AI vs Tally AI) already covered the same 4-vendor lineup with an AI-capability angle - swapped 4th vendor to Google Forms to diversify keywords, kept the pricing-model angle, and linked the survey article as an internal link (same approach as the #249 precedent). 2,645 words; PK "form builder pricing" exactly 4x body (cs+ci; intro/at-a-glance H2/fit-section lead/bottom line); 8 long-tails incl. Typeform pricing 2026, Tally vs Typeform, Google Forms alternatives, cheapest form builder, free form builder; 2 tables (5x5 comparison + 5x5 ROI at 1K/5K/10K/50K responses); FAQ H2 + 5 H3; 3 valid internal links (AI survey tools, ecommerce pricing, newsletter pricing); no banned words. Pricing verified Dec 2026 from official pages: Tally free unlimited (fair use), Pro $24/mo yearly, Business $74; Typeform Basic $39/28 promo (100 resp/mo, 1 user), Plus $79/56 (1,000, 3 users), Business $129/91 (10,000, 5 users), Growth Flow $379/266, Contacts & Automations add-on from $29; Jotform Starter free (5 forms/100 subs), Bronze $34 (1,000), Silver $39 (2,500), Gold $99 (10,000, HIPAA available), monthly billing up to 20% more, ALL self-serve plans locked to 1 user; Google Forms $0 unlimited with functional ceiling (no native payments, file uploads need respondent Google sign-in + count against owner Drive quota, Google branding cannot be removed, logic is section-jump only). Key hook: 1,000 responses/mo = $0 Tally/GF vs $34 Jotform vs $79 Typeform; 10K/mo 5 seats = $24 Tally vs $129 Typeform (5.4x). Build passed: 358 tools + 263 articles, IndexNow 200 (1 URL), OG generated. Commit 4656c6930 pushed to aitoolbox-hk main; deploy_cf_en.py --upload attempt 1 OK; live article + OG verified HTTP 200. Files: scripts/_tmp_article_263.md, scripts/check_article_263.py, scripts/_fix_article_263.py, scripts/_append_article_263.py. WORKFLOW NOTE: bash heredocs with embedded quotes fail in this environment ("unexpected EOF") - apply file edits via a Python fix-script file instead; append to this memory via Python script, not cat-heredoc.
"""

with open(MEM, "r", encoding="utf-8") as f:
    cur = f.read()
if "2026-12-22: Added article #263" in cur:
    print("already appended, skip")
else:
    if not cur.endswith("\n"):
        cur += "\n"
    cur += entry
    with open(MEM, "w", encoding="utf-8") as f:
        f.write(cur)
    print("appended, new size:", len(cur))
