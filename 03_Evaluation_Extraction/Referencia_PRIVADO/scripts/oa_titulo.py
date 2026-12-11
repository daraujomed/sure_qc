import sys, json, urllib.request, urllib.parse
def q(title):
    u = 'https://api.openalex.org/works?per-page=3&filter=title.search:' + urllib.parse.quote(title.replace(',', ' '))
    try:
        d = json.load(urllib.request.urlopen(u, timeout=40))
    except Exception as e:
        return f'erro {e}'
    out = []
    for w in d.get('results', []):
        ids = w.get('ids', {})
        oa = (w.get('open_access') or {}).get('oa_status')
        out.append(f"{(w.get('display_name') or '')[:70]} | {w.get('publication_year')} | oa={oa} | pmcid={'sim' if ids.get('pmcid') else 'não'} | doi={w.get('doi')}")
    return '\n      '.join(out) or 'nada'
for line in sys.stdin:
    if '||' not in line: continue
    lab, t = [x.strip() for x in line.split('||', 1)]
    print(f'{lab}: {q(t)}')
