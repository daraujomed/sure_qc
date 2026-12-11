"""Visão compacta de uma revisão examinada (D-059), sem números de resultado: SoF (linhas com nº de estudos, dígitos
mascarados), gráficos de floresta (legenda curta) com estado de cada estudo, e menções a cluster/crossover/quasi."""
import json,re,sys
B='/home/user/SURE-QC/03_Evaluation_Extraction/Referencia_PRIVADO'
c=sys.argv[1]; only=set(int(x) for x in sys.argv[2:]) if len(sys.argv)>2 else None
d=json.load(open(f'{B}/exame/{c}.json')); R=open(f'{B}/texto_pdf/{c}_bruto.txt',errors='replace').read()
L=open(f'{B}/texto_pdf/{c}.txt',errors='replace').read().split('\n')
M=lambda s: re.sub(r'\d','#',s)
print(f'## {c} ({d["formato"]}) tema={d["tema_excluido"]}')
for l in L:
    m=re.search(r'\((\d+) (RCTs?|studies|study|trials?)\)',l)
    if m and 'records' not in l: print('  SoF:', re.sub(r' {2,}',' · ',M(l.strip()))[:120].replace('#','#'), '<k=%s>'%m.group(1))
for i,f in enumerate(d['florestas']):
    if only and i+1 not in only: continue
    leg=re.sub(r'\s+',' ',f['legenda']); leg=re.sub(r'^.*?(Forest plot|Analysis)','\\1',leg)
    print(f' F{i+1} [{f["medida"][:1]}] n={f["n"]} L={f["livres"]}: {M(leg)[:110]}')
    print('     ', ', '.join(f'{e[0]}={e[1]}' for e in f['estudos'])[:400])
for w in ['cluster','cross-?over','quasi']:
    ms=[M(R[max(0,m.start()-90):m.end()+40]).replace('\n',' ') for m in re.finditer(w,R,re.I)]
    rel=[s for s in ms if re.search(r'(19|20)\d\d|#### ?\[|included|we found|identified',s,re.I) and 'Had we' not in s]
    if rel: print(f'  {w}:', ' ‖ '.join(rel[:2])[:300])
