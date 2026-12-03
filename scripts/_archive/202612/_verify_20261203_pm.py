"""Independent online check for 2026-12-03 EN pm briefs.
Browser UA required (otherwise 403). Strip tags / unescape entities before
matching so news-inlink <a> anchors do not cause false MISS.
"""
import html
import json
import re
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace")


def visible_text(page):
    page = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", page)
    # Restore news-inlink anchors to their inner text WITHOUT inserting a space:
    # `<a>Cursor</a>'s` renders as "Cursor's", not "Cursor 's". Inserting a space
    # here caused a false MISS on 2026-12-03 pm-104 summary (known trap).
    page = re.sub(r'(?is)<a[^>]*class="news-inlink"[^>]*>(.*?)</a>', r'\1', page)
    page = re.sub(r"(?s)<[^>]+>", " ", page)
    return re.sub(r"\s+", " ", html.unescape(page))


news_status, news_page = fetch("https://www.aitoolbox.hk/news/")
print("GET /news/ ->", news_status, "| contains 2026-12-03:", "2026-12-03" in news_page)

url = "https://www.aitoolbox.hk/news/2026-12-03/"
status, page = fetch(url)
text = visible_text(page)
print("GET", url, "->", status)

with open("data/news_2026-12-03_pm_en.json", encoding="utf-8") as f:
    items = json.load(f)

ok = True
for it in items:
    title = it["title"]
    summ = " ".join(it["summary"].split()[:10])
    comm = " ".join(it["commentary"].split()[:10])
    a, b, c = title in text, summ in text, comm in text
    ok &= a and b and c
    print(it["id"], "title=%s summary=%s commentary=%s" % (a, b, c), "|", title)

print("x.com raw occurrences in page HTML:", page.count("x.com"))
print("RESULT:", "PASS" if (ok and status == 200 and "2026-12-03" in news_page) else "FAIL")
