"""Exame de uma revisão (D-059): SoF (ordem dos desfechos e nº de estudos), gráficos de floresta no PDF (legenda,
medida, estudos) e acesso gratuito de cada ensaio (D-034: PMC ou OpenAlex gold/diamond/hybrid/bronze).
NÃO exibe números de resultado: dígitos mascarados, exceto contagens de estudos e numeração de figuras/análises.
Uso: python3 -I exame_ma.py CDxxxxxx  (requer texto_pdf/CD.txt e CD_bruto.txt). Salva JSON em exame/CD.json"""
import re, sys, json, os, time, urllib.request, urllib.parse
B='/home/user/SURE-QC/03_Evaluation_Extraction/Referencia_PRIVADO'
cd=sys.argv[1]
L=open(f'{B}/texto_pdf/{cd}.txt',encoding='utf-8',errors='replace').read().split('\n')
R=open(f'{B}/texto_pdf/{cd}_bruto.txt',encoding='utf-8',errors='replace').read()
RL=R.split('\n')
M=lambda s: re.sub(r'\d','#',s)
NAME=r"[A-Z][A-Za-z'À-ſ\-]+(?: [A-Z][A-Za-z'\-]+)?(?: (?:et al|and|&) ?[A-Za-z]*)? (?:19|20)\d\d[a-z]?"
# ---------- SoF
sof=[]
for i,l in enumerate(RL):
    m=re.match(r'^Summary of findings (\d+)\. (.*)',l)
    if not m or (i+1<len(RL) and RL[i+1].strip()=='' and False): continue
    if any(s['n']==m.group(1) for s in sof): continue
    end=next((j for j in range(i,min(i+700,len(RL))) if RL[j].startswith('GRADE Working Group')), min(i+400,len(RL)))
    blk=RL[i:end]; rows=[]; last=0
    for j,x in enumerate(blk):
        k=re.search(r'\((\d+) (RCTs?|studies|study|trials?|stud)',x)
        if not k: continue
        cand=''
        for y in reversed(blk[last:j]):
            s=y.strip()
            if 3<=len(s)<=70 and re.match(r'^[A-Z]',s) and not re.match(r'^(Library|Copyright|Cochrane|Outcomes|Anticipated|Risk with|Relative|Certainty|Comments|No\. of|№|Follow|Assessed|Measured|Scale|Lower|Higher|RR |OR |MD |SMD |HR |The mean|Mean|Not |Low|Moderate|High|Very)',s) and 'per 1' not in s:
                cand=s
        rows.append((int(k.group(1)),M(cand)[:60])); last=j+1
    sof.append({'n':m.group(1),'titulo':M(m.group(2))[:110],'linhas':rows})
# ---------- forest plots
fps=[]
for i,l in enumerate(L):
    if not re.search(r'Study or [Ss]ubgroup',l): continue
    cap=''
    for j in range(i-1,max(i-40,0),-1):
        if re.search(r'(Figure \d+\.|Analysis \d+\.\d+)',L[j]):
            cap=' '.join(x.strip() for x in L[j:j+3]); break
    names=[]
    for x in L[i+1:i+450]:
        s=x.strip()
        if re.search(r'Study or [Ss]ubgroup|Test for subgroup differences|^Analysis \d+\.\d+\. Comparison|^Figure \d+\.',s): break
        if not s or re.match(r'^(Total|Subtotal|Heterogeneity|Test for|Footnotes|Risk of bias|Favours|\(|\d+\.\d+|[a-z]\b)',s): continue
        cell=re.split(r'\s{2,}',s)[0].strip()
        rest=s[len(cell):]
        if re.search(r'[A-Za-z]{2}',cell) and re.search(r'\d',rest) and len(cell)<=45 and not re.search(r'%|Events|Mean|Weight|Total',cell):
            cell=re.sub(r'(?<=[A-Za-z0-9\)])[a-d]$','',cell) if re.search(r'(19|20)\d\d[a-z]{2}$',cell) or not re.search(r'(19|20)\d\d',cell) else cell
            if cell not in names: names.append(cell)
    meas=re.findall(r'(Risk Ratio|Odds Ratio|Std\. Mean Difference|Mean Difference|Risk Difference|Hazard Ratio|Peto Odds Ratio|Rate Ratio|IV, Random|M-H|IV, Fixed)',' '.join(L[max(i-6,0):i+2]))
    fps.append({'legenda':re.sub(r'\s+',' ',cap)[:200],'medida':meas[:2],'estudos':names})
# ---------- referências por estudo
novo = bool(re.search(r'Supplementary material \d+', R))
refs={}  # nome -> lista de (doi, pmid, trecho)
def ids(t):
    d=re.findall(r'(?:doi\.org/|DOI:\s*|\[DOI:\s*)(10\.\d{4,9}/[^\s\]]+)',t,re.I)
    p=re.findall(r'PMID:?\s*(\d{6,9})',t)
    return [x.rstrip('.,;)') for x in d], p
allnames=sorted({n for f in fps for n in f['estudos']})
if novo:
    cites={}
    for nm0 in sorted({n for f in fps for n in f['estudos']}):
      pats=[nm0]+([nm0[:-1]] if re.search(r'(19|20)\d\d[a-z]$',nm0) else [])
      found=[m for pp in pats for m in re.finditer(r"("+r'\s+'.join(map(re.escape,pp.split()))+r")\s*\[([\d, \-–\n]+)\]",R)]
      if not found and len(pats)>1: pass
      for m in (found if found else []):
        nums=[]
        for part in re.split(r',\s*',m.group(2).replace('\n',' ')):
            if re.match(r'^\d+[\-–]\d+$',part):
                a,b=map(int,re.split(r'[\-–]',part)); nums+=list(range(a,b+1))
            elif part.strip().isdigit(): nums.append(int(part))
        cites.setdefault(nm0,set()).update(nums)
    st=[i for i,l in enumerate(RL) if l.strip()=='REFERENCES']
    reflist={}
    if st:
        cur=None
        for l in RL[st[-1]+1:]:
            mm=re.match(r'^(\d{1,3})\. ([A-Za-z*'].*)',l)
            if mm and int(mm.group(1)) not in reflist: cur=int(mm.group(1)); reflist[cur]=mm.group(2); continue
            if cur: reflist[cur]+=' '+l
    for n in allnames:
        refs[n]=[ids(reflist.get(k,''))+(reflist.get(k,'')[:400],) for k in sorted(cites.get(n,[]))]
else:
    a=R.find('References to studies included in this review'); b=R.find('References to studies excluded',a)
    sec=R[a:b if b>0 else a+300000]
    ents=re.split(r'\n(?=[^\n]{1,70} \{(?:published|unpublished))',sec)
    for e in ents:
        mm=re.match(r'^([^\n]{1,70}?) \{(?:published|unpublished)',e)
        if not mm: continue
        nm=mm.group(1).strip(); body=e[len(mm.group(0)):]
        body=body.split('}',1)[-1] if body.lstrip().startswith(('data','and')) or '}' in body[:40] else body
        parts=re.split(r"\n(?=\*?[A-Z][A-Za-z'\u00C0-\u017F\-]+(?: [A-Z][a-z]+)? [A-Z]{1,3}[,.])",body)
        refs[nm]=[ids(x.replace('\n',' '))+(x.replace('\n',' ')[:400],) for x in parts if len(x.strip())>20]
# ---------- OpenAlex
UA={'User-Agent':'sure-qc-research-script'}
def oa_batch(key,vals):
    out={}
    vals=list(dict.fromkeys(vals))
    for i in range(0,len(vals),40):
        ch=vals[i:i+40]
        u=f'https://api.openalex.org/works?per-page=100&select=doi,ids,open_access,type&filter={key}:'+'|'.join(urllib.parse.quote(v,safe='/') for v in ch)
        for k in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40) as r: j=json.load(r); break
            except Exception: time.sleep(2**k); j=None
        for w in (j or {}).get('results',[]):
            st=(w.get('open_access') or {}).get('oa_status'); pmc=bool((w.get('ids') or {}).get('pmcid'))
            d=(w.get('doi') or '').lower().replace('https://doi.org/','')
            pm=(w.get('ids') or {}).get('pmid','').rsplit('/',1)[-1]
            if d: out['doi:'+d]=(st,pmc)
            if pm: out['pmid:'+pm]=(st,pmc)
        time.sleep(0.3)
    return out
dois=[d.lower() for v in refs.values() for (dl,pl,_) in v for d in dl]
pmids=[p for v in refs.values() for (dl,pl,_) in v for p in pl]
OA={}; OA.update(oa_batch('doi',dois)); OA.update(oa_batch('ids.pmid',pmids))
LIVRE={'gold','diamond','hybrid','bronze'}
def titulo_de(tr):
    m=re.search(r'(?:et al\.?|[A-Z]{1,3}\.)\s+([A-Z][^.?]{15,220}[.?])',tr)
    return m.group(1).rstrip('.?') if m else ''
TCACHE={}
def oa_titulo(t):
    if t in TCACHE: return TCACHE[t]
    u='https://api.openalex.org/works?per-page=3&select=title,doi,ids,open_access&filter=title.search:'+urllib.parse.quote(re.sub(r'[,:;|]',' ',t)[:200])
    j=None
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40) as r: j=json.load(r); break
        except Exception: time.sleep(2**k)
    best=None
    tok=lambda x:set(re.findall(r'[a-z]{3,}',x.lower()))
    for w in (j or {}).get('results',[]):
        a,b=tok(t),tok(w.get('title') or '')
        sim=len(a&b)/max(1,len(a|b))
        if sim>=0.6 and (best is None or sim>best[0]):
            best=(sim,(w.get('open_access') or {}).get('oa_status'),bool((w.get('ids') or {}).get('pmcid')))
    time.sleep(0.2); TCACHE[t]=best; return best
def estado(nm):
    rr=refs.get(nm)
    if rr is None:
        k=[x for x in refs if x.split()[0]==nm.split()[0] and x.split()[-1][:4]==nm.split()[-1][:4]]
        rr=refs.get(k[0]) if k else None
    if not rr: return '?','sem referência localizada'
    det=[]; livre=False; temid=False
    for dl,pl,tr in rr:
        for key in ['doi:'+d.lower() for d in dl]+['pmid:'+p for p in pl]:
            temid=True
            if key in OA:
                st,pmc=OA[key]; det.append(f'{st}{"+PMC" if pmc else ""}')
                if pmc or st in LIVRE: livre=True
            else: det.append('n/e')
        if not dl and not pl:
            t=titulo_de(tr)
            if t:
                b=oa_titulo(t)
                if b:
                    temid=True; det.append(f'titulo~{b[1]}{"+PMC" if b[2] else ""}')
                    if b[2] or b[1] in LIVRE: livre=True
    return ('L' if livre else ('F' if temid else '?')), ','.join(det) or 'sem DOI/PMID'
# ---------- desenho
def desenho(nm):
    sn=nm.split()[0]; f=set()
    for m in re.finditer(re.escape(sn),R):
        w=R[max(0,m.start()-250):m.end()+250].lower()
        if 'cluster' in w: f.add('cluster?')
        if re.search(r'cross-?over',w): f.add('crossover?')
    return ','.join(sorted(f))
res={'codigo':cd,'formato':'novo' if novo else 'antigo','sof':sof,'florestas':[],'refs':{n:[(dl,pl,re.sub(r'\d','#',tr)) for dl,pl,tr in v] for n,v in refs.items() if n in allnames}}
for f in fps:
    est=[(n,)+estado(n)+(desenho(n),) for n in f['estudos']]
    res['florestas'].append({**f,'estudos':est,'n':len(est),'livres':sum(e[1]=='L' for e in est)})
tema=re.search(r'autis|Graves',R[:20000],re.I)
res['tema_excluido']=bool(tema)
os.makedirs(f'{B}/exame',exist_ok=True)
json.dump(res,open(f'{B}/exame/{cd}.json','w'),ensure_ascii=False,indent=1)
print(f"## {cd} ({res['formato']}) tema_excluido={res['tema_excluido']}")
for s in sof:
    print(f" SoF {s['n']}: {s['titulo']}")
    print('   ', ' | '.join(f'{k}:{nm}' for k,nm in s['linhas'])[:700])
for i,f in enumerate(res['florestas']):
    leg=f['legenda']; o=re.search(r'outcome:?\s*(.*)',leg,re.I)
    print(f" F{i+1} {M(leg)[:70]} … {('DESFECHO: '+M(o.group(1))[:80]) if o else M(leg[70:160])} | {f['medida'][:1]} | n={f['n']} livres={f['livres']}")
    print('    ', '; '.join(f"{e[0]}[{e[1]}{('/'+e[3]) if e[3] else ''}]" for e in f['estudos'])[:600])
