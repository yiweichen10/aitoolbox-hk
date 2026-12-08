# -*- coding: utf-8 -*-
import os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
entry1 = """
2026-12-08: Added article #249 comparing live chat software pricing (Intercom vs Zendesk vs Crisp vs Tawk.to). 2,787 words; PK "live chat software" exactly 4x body (cs+ci; intro/H2 "At a glance"/fit body/bottom line); 9 keywords incl. Intercom alternatives, Zendesk vs Intercom, cheapest live chat, free live chat for websites, Crisp pricing, Tawk.to pricing, Intercom pricing 2026; 4-row x 5-col comparison table; FAQ H2 + 5 H3; 4 valid internal links (service desk, email verification, CRM, AI customer service tools); no banned words. Pricing verified from official pages Dec 2026: Intercom Essential $39/Advanced $99/Expert $139 per full seat annual (official help doc updated Nov 6 2026) + Fin $0.99/outcome, Fin Voice $1.99, Copilot $29/teammate, Pro add-on from $100/workspace, Early Stage 93% off; Zendesk Suite Team $55/Growth $89/Professional $115 annual, Support Team $19 entry, automated resolutions ~$1.50 committed/$2.00 PAYG (cross-checked Zendesk blog Nov 2026 + MyLiveChat Nov 28 + deal site); Crisp new 2026 EUR lineup Free 2 seats/Mini EUR45 4 seats/Essentials EUR95 10 seats/Plus EUR295 20+, +EUR10/seat, AI quota ~EUR5:90convs/EUR25:450/EUR75:1350 (~EUR0.056/conv); Tawk.to free forever w/ badge, branding removal $29, AI Assist from $29, hired agents $1/hr, claims 99% users on free. Collision scan flagged existing best-ai-customer-service-tools-2026 (Fin vs Zendesk AI vs Tidio vs Ada) - assessed as different angle (capability vs pricing model) and linked to it instead. Build: 344 tools + 249 articles, IndexNow 200, OG generated. Commit 6462d73ce pushed to aitoolbox-hk main; deploy_cf_en.py --upload OK (380 files); live article + OG verified HTTP 200. Files: scripts/_tmp_article_249.md, scripts/check_article_249.py.
"""
p1 = os.path.join(BASE, ".workbuddy-ai", "memory", "automations", "5d9eccfb-6053-4b6f-9d24-13792e03ab05", "memory.md")
open(p1, "a", encoding="utf-8").write(entry1)

entry2 = """# 2026-12-08

- EN site article #249: live chat software pricing (Intercom vs Zendesk vs Crisp vs Tawk.to), 2,787 words, PK 4x, 9 keywords, FAQ x5, 4x5 table, 4 internal links, no banned words. All pricing from official pages. Build/deploy/push OK (commit 6462d73ce), live 200.
"""
p2 = os.path.join(BASE, ".workbuddy-ai", "memory", "2026-12-08.md")
mode = "a" if os.path.exists(p2) else "w"
with open(p2, mode, encoding="utf-8") as f:
    if mode == "a":
        f.write("\n")
    f.write(entry2)
print("memory written OK")
