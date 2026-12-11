"""Gráficos de floresta em texto extraído com pdftotext -layout: legenda e nomes dos estudos, SEM números."""
import re, sys
t = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
for i, l in enumerate(t):
    if 'Study or Subgroup' not in l: continue
    cap = ''
    for j in range(i - 1, max(i - 15, 0), -1):
        if re.search(r'Analysis \d+\.\d+|Figure \d+|Outcome \d+', t[j]):
            cap = ' '.join(x.strip() for x in t[j:j + 2]); break
    names, subs = [], []
    for x in t[i + 1:i + 60]:
        s = x.strip()
        if s.startswith('Test for overall effect') and names: break
        m = re.match(r'^([A-Z][A-Za-z\'\-\. ]+?\s(?:19|20)\d\d[a-z]{0,3})\b', s)
        if m: names.append(m.group(1))
        g = re.match(r'^(\d+\.\d+\.\d+)\s+([A-Za-z][^0-9]{0,40})', s)
        if g: subs.append(g.group(1) + ' ' + g.group(2).strip())
    meas = re.findall(r'(Risk Ratio|Odds Ratio|Mean Difference|Std\. Mean Difference|Risk Difference|Hazard Ratio|Peto)', ' '.join(t[i - 3:i + 1]))
    print('-', re.sub(r'\d{3,}', '#', cap)[:150])
    print('    medida:', meas[:1], '| n =', len(names), '|', '; '.join(names), ('| subgr: ' + ' / '.join(subs)) if subs else '')
