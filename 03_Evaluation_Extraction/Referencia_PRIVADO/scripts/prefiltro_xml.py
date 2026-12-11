"""Pré-filtro de E2 e E4 pelo XML aberto (Europe PMC) de uma revisão Cochrane, sem dados de resultado.
E2: maior número de ECR num desfecho do SoF. E4 (condição necessária): nº de estudos incluídos com
pelo menos uma referência gratuita (PMC no OpenAlex ou oa_status gold/hybrid/bronze/diamond)."""
import json, re, subprocess, sys, time, os
def get(url):
    return subprocess.run(['curl', '-s', '-m', '120', '--cacert', '/root/.ccr/ca-bundle.crt', url], capture_output=True, text=True).stdout
def oa(doi=None, pmid=None):
    key = f'doi:{doi}' if doi else f'pmid:{pmid}'
    out = get(f'https://api.openalex.org/works/{key}?select=open_access,ids,locations')
    try: d = json.loads(out)
    except Exception: return None
    st = (d.get('open_access') or {}).get('oa_status')
    pmc = bool((d.get('ids') or {}).get('pmcid'))
    return st in ('gold', 'hybrid', 'bronze', 'diamond') or pmc
pmcid, rot = sys.argv[1], sys.argv[2]
f = f'/tmp/claude-0/s/046880387577/scratchpad/xml2/{pmcid}.xml'
if not os.path.exists(f) or os.path.getsize(f) < 5000:
    open(f, 'w').write(get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML'))
x = open(f, encoding='utf-8', errors='replace').read()
# E2: SoF
kmax = 0
for t in re.findall(r'<table-wrap[^>]*>(.*?)</table-wrap>', x, re.S):
    if re.search(r'<label>Summary of findings', t):
        txt = re.sub('<[^>]+>', ' ', t)
        for k in re.findall(r'\((\d+)\s+(?:RCTs?|studies|study|trials?)\)', txt): kmax = max(kmax, int(k))
# referências numeradas
refs = {}
for rid, body in re.findall(r'<ref id="[^"]*-bib-(\d+)">(.*?)</ref>', x, re.S):
    doi = re.findall(r'ext-link-type="doi" xlink:href="([^"]+)"', body)
    pmid = re.findall(r'ext-link-type="pubmed" xlink:href="(\d+)"|PUBMED: (\d+)', body)
    pm = [a or b for a, b in pmid]
    refs[int(rid)] = (doi[0] if doi else None, pm[0] if pm else None)
body = re.sub(r'<[^>]+>', '', x)
study_refs = {}
for name, nums in re.findall(r'([A-Z][A-Za-z\'\-]+(?: [A-Z][A-Za-z\'\-]+)? (?:19|20)\d\d[a-z]?) \[(\d+(?:\s*[,–-]\s*\d+)*)\]', body):
    ns = set()
    for part in re.split(r'\s*,\s*', nums):
        if re.search(r'[–-]', part):
            a, b = re.split(r'\s*[–-]\s*', part); ns.update(range(int(a), int(b) + 1))
        else: ns.add(int(part))
    study_refs.setdefault(name, set()).update(ns)
# estudos incluídos: nomes citados na seção de estudos incluídos (heurística: todos os estudos com [n])
ok = 0; checked = 0
for name, ns in study_refs.items():
    hit = False
    for n in sorted(ns)[:6]:
        doi, pm = refs.get(n, (None, None))
        if not (doi or pm): continue
        r = oa(doi=doi) if doi else oa(pmid=pm); time.sleep(0.1)
        if r: hit = True; break
    checked += 1; ok += hit
print(f'{rot} {pmcid} | E2 kmax_SoF={kmax} | estudos com [ref]={checked} | com referência gratuita={ok}')
