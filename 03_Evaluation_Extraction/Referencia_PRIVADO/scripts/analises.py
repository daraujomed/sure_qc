"""Lista os gráficos de floresta (blocos com 'Study or Subgroup') de uma revisão Cochrane
convertida em texto: rótulo da análise e nomes dos estudos, SEM números de resultado."""
import re, sys
f = sys.argv[1]
lines = open(f, encoding='utf-8').read().split('\n')
idx = [i for i, l in enumerate(lines) if 'Study or Subgroup' in l]
for n, i in enumerate(idx):
    lab = ''
    for j in range(i, max(i-8, 0), -1):
        m = re.search(r'Analysis (\d+\.\d+)[.:]?\s*(.*)', lines[j])
        if m: lab = m.group(1) + ' ' + (m.group(2) + ' ' + (lines[j+1] if not lines[j+1].startswith('|') else ''))[:140]; break
    end = idx[n+1] if n+1 < len(idx) else i+150
    studies = []
    for l in lines[i:end]:
        if l.startswith('Test for overall effect') and studies and 'Total' in ' '.join(lines[i:end]): pass
        mm = re.match(r'^\|?\s*([A-Z][A-Za-z\'\-\. ]+?\s(?:19|20)\d\d[a-z*]{0,3})\s*(\||\s\d)', l)
        if mm and mm.group(1) not in studies: studies.append(mm.group(1))
    sub = [l.strip()[:60] for l in lines[i:end] if re.match(r'^\d+\.\d+\.\d+\s', l.strip())]
    print(f'[{n+1}] Analysis {re.sub(chr(92)+"d+(?=[^.]*$)", "", lab) if False else lab}'.replace('\n',' ')[:170])
    print('    meth:', re.findall(r'(M-H|IV|Peto),\s*(Fixed|Random)', lines[i])[:1], '| n_estudos:', len(studies), '|', '; '.join(studies))
    if sub: print('    subgrupos:', [re.sub(r'\d+(\.\d+)?%?$', '', s) for s in sub][:6])
