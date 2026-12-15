import json
d = json.load(open('data/news_en.json', encoding='utf-8'))
print('archive total:', len(d))
kws = ['computer use', 'gemini', 'nemotron', 'decision model', 'jev',
       'metr', 'parliament', 'unredacted', 'nginx', 'http/2', 'weird machine',
       'mochi', 'judgement bubble', 'teleoperation', 'skydive']
for kw in kws:
    hits = [(x.get('id'), x.get('title', '')[:70]) for x in d
            if kw.lower() in (x.get('title', '') + ' ' + x.get('summary', '')).lower()]
    print('\n===', kw, '->', len(hits))
    for h in hits[-6:]:
        print('   ', h)
