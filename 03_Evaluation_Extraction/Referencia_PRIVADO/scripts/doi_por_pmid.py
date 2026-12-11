# DOI e oa_status por PMID (D-056): OpenAlex em lotes; o que faltar, Europe PMC (www.ebi.ac.uk). Falha vira "ERRO", nunca exclusão.
# Uso: python3 -I doi_por_pmid.py pmids.txt saida.tsv
import sys,json,time,urllib.request,urllib.parse
UA={'User-Agent':'sure-qc-research-script'}
def get(url):
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40) as r: return json.load(r)
        except Exception as e: time.sleep(2**k)
    return None
P=[l.strip() for l in open(sys.argv[1]) if l.strip()]
res={}
for i in range(0,len(P),50):
    ch=P[i:i+50]
    j=get('https://api.openalex.org/works?per-page=100&select=ids,doi,open_access,title&filter=ids.pmid:'+'|'.join(ch))
    for w in (j or {}).get('results',[]):
        pm=(w.get('ids') or {}).get('pmid','').rsplit('/',1)[-1]
        res[pm]=('openalex',(w.get('doi') or '').replace('https://doi.org/',''),str((w.get('open_access') or {}).get('oa_status')))
    time.sleep(0.5)
for pm in P:
    if pm in res: continue
    j=get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&query='+urllib.parse.quote(f'EXT_ID:{pm} AND SRC:MED'))
    r=((j or {}).get('resultList') or {}).get('result') or []
    res[pm]=('europepmc',r[0].get('doi',''),'') if r else ('ERRO','','')
    time.sleep(0.3)
open(sys.argv[2],'w').write(''.join(f'{pm}\t{res[pm][0]}\t{res[pm][1]}\t{res[pm][2]}\n' for pm in P))
import collections; print(collections.Counter(v[0] for v in res.values()), 'sem DOI:', sum(1 for v in res.values() if not v[1]))
