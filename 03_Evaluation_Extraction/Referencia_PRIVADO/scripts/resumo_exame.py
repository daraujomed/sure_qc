"""Resumo compacto do exame de uma revisão (D-059): ordem dos desfechos no SoF (pelos nomes dos gráficos do PDF),
e para cada gráfico de floresta: desfecho, medida, n, livres (L), não resolvidos (?), sinais de desenho. Sem números de resultado."""
import json,re,sys
B='/home/user/SURE-QC/03_Evaluation_Extraction/Referencia_PRIVADO'
c=sys.argv[1]; d=json.load(open(f'{B}/exame/{c}.json'))
R=open(f'{B}/texto_pdf/{c}_bruto.txt',encoding='utf-8',errors='replace').read()
M=lambda s: re.sub(r'\d','#',s)
def desf(f):
    o=re.search(r'outcome:?\s*(?:[\d.]+\s*)?([^|]{3,70})',f['legenda'],re.I)
    return (o.group(1) if o else f['legenda'][-70:]).strip()
sofs=[(m.start(),m.group(1)) for m in re.finditer(r'Summary of findings (\d+)\. ',R)]
print(f"## {c} ({d['formato']}) tema={d['tema_excluido']} | SoF: " + ' || '.join(f"{s['n']}: {s['titulo'][:60]} k={[k for k,_ in s['linhas']]}" for s in d['sof'])[:600])
for i,f in enumerate(d['florestas']):
    o=desf(f); key=re.sub(r'[^a-z ]','',o.lower())[:25].strip()
    pos=''
    for st,n in sofs:
        j=R.lower().find(key,st,st+8000) if key else -1
        if j>0: pos=f'SoF{n}@{j-st}'; break
    q=sum(e[1]=='?' for e in f['estudos']); fl=sorted({x for e in f['estudos'] for x in (e[3] or '').split(',') if x})
    print(f" F{i+1}: {M(o)[:55]} | {f['medida'][:1]} | n={f['n']} L={f['livres']} ?={q} {fl if fl else ''} {pos}")
