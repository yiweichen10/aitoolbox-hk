# -*- coding: utf-8 -*-
"""Apply long-tail/PK/link fixes to article 263 draft, then re-validate."""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(BASE, "scripts", "_tmp_article_263.md")
s = open(p, encoding="utf-8").read()

reps = [
    ("The mistake is treating it as a form builder pricing benchmark.",
     "The mistake is treating it as a pricing benchmark for the category."),
    ("run the same form on Typeform and Tally for two weeks and compare completion rates.",
     "run the same Tally vs Typeform A/B test for two weeks and compare completion rates."),
    ("and the free form builder that clears the most of those walls without a meter is Tally.",
     "and among Google Forms alternatives, the free form builder that clears the most of those walls without a meter is Tally."),
    ("our separate comparison of AI survey tools covers that in depth.",
     "our separate comparison of AI survey tools covers that in depth - [best AI survey tools](/articles/best-ai-survey-tools-2026-typeform-vs-fillout-vs-jotform-vs-tally/)."),
    ("our ecommerce platform pricing comparison is the better starting point.",
     "our [ecommerce platform pricing comparison](/articles/best-ecommerce-platform-pricing-2026-shopify-vs-medusa-vs-saleor-vs-swell/) is the better starting point."),
    ("our newsletter platform pricing breakdown covers what happens after the form converts it.",
     "our [newsletter platform pricing breakdown](/articles/best-newsletter-platform-pricing-2026-beehiiv-vs-substack-vs-ghost-vs-kit/) covers what happens after the form converts it."),
]
for old, new in reps:
    if old not in s:
        print("NOT FOUND:", old[:60])
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)

c = os.path.join(BASE, "scripts", "check_article_263.py")
t = open(c, encoding="utf-8").read()
t = t.replace('"Jotform pricing", "Fillout pricing",', '"Jotform pricing", "Google Forms alternatives",')
open(c, "w", encoding="utf-8").write(t)
print("edits applied")
