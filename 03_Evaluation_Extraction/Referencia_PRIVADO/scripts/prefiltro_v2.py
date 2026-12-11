"""Pré-filtro v2 (2026-12-11, D-041). Só aplica CONDIÇÕES NECESSÁRIAS de E2, E4 e E5. Nunca imprime dados de resultado.
Entrada (stdin): linhas "rótulo PMID DOI". Saída: uma linha por candidata, com veredito:
  EXCLUI-E2  : o resumo diz que a revisão incluiu menos de 3 estudos (maior número citado < 3), ou o SoF do XML tem no máximo 2 ECR
  EXCLUI-E4  : XML aberto disponível e menos de 3 estudos citados têm referência gratuita (regra do D-034)
  EXCLUI-E5  : XML aberto diz que as análises estão no material suplementar ("Analysis x.y in Supplementary material")
  PEDIR-PDF  : nenhuma condição necessária falhou (o PDF decide)
  ERRO       : falha de acesso; a candidata NÃO é excluída e é reavaliada
Falha de acesso nunca vira zero."""
import json, re, subprocess, sys, time
CA = '/root/.ccr/ca-bundle.crt'
def get(url, tries=3):
    for i in range(tries):
        r = subprocess.run(['curl', '-s', '-m', '120', '--cacert', CA, '-w', '\n%{http_code}', url], capture_output=True, text=True)
        body, _, code = r.stdout.rpartition('\n')
        if code == '200': return 200, body
        if code in ('404', '500'): return int(code), ''   # 500 = texto fora do subconjunto aberto (persistente); 503/429/0 = transitório, repete
        time.sleep(3 * (i + 1))
    return int(code) if code.isdigit() else 0, ''
NUM = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split())}
NUM.update({'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80, 'ninety': 90, 'hundred': 100})
def tonum(tok):
    t = tok.lower().replace(',', '')
    if t.isdigit(): return int(t)
    parts = re.split(r'[- ]', t)
    if all(p in NUM for p in parts): return sum(NUM[p] for p in parts)
    return None
_W = '|'.join(sorted(NUM, key=len, reverse=True))
NUMRE = r'(\d[\d,]*|(?:' + _W + r')(?:-(?:one|two|three|four|five|six|seven|eight|nine))?)'
UNIT = r'(?:randomi[sz]ed\s+)?(?:controlled\s+)?(?:clinical\s+)?(?:parallel[- ]group\s+)?(?:studies|study|trials|trial|RCTs|RCT)\b'
_UNITS = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
_TENS = {'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80, 'ninety': 90}
def words2num(txt):
    """Converte números por extenso em dígitos ("One hundred and two" -> "102"; "Sixteen" -> "16")."""
    toks = re.split(r'(\s+|-)', txt); out = []; i = 0
    def isnum(t): return t.lower().strip(',') in _UNITS or t.lower().strip(',') in _TENS or t.lower() in ('hundred', 'thousand')
    while i < len(toks):
        t = toks[i]
        if t and isnum(t) and t.lower() not in ('hundred', 'thousand'):
            total = cur = 0; j = i; last = i
            while j < len(toks):
                w = toks[j].lower().strip(',')
                if toks[j].strip() == '' or toks[j] == '-': j += 1; continue
                if w in _UNITS: cur += _UNITS[w]
                elif w in _TENS: cur += _TENS[w]
                elif w == 'hundred': cur = max(cur, 1) * 100
                elif w == 'thousand': total += max(cur, 1) * 1000; cur = 0
                elif w == 'and' and j + 2 < len(toks) and isnum(toks[j + 2]): j += 1; continue
                else: break
                last = j; j += 1
            out.append(str(total + cur)); i = last + 1
        else:
            out.append(t); i += 1
    return ''.join(out)
UNIT2 = r'(?:randomi[sz]ed\s+)?(?:controlled\s+)?(?:clinical\s+)?(?:parallel[- ]group\s+)?(?:studies|study|trials|trial|RCTs|RCT)\b'
NOSENT = r'(?:(?!\.\s+[A-Z]).){0,250}?'
def included_count(txt):
    t = words2num(txt); ks = []
    pats = [r'\binclud(?:ed|es|ing)\b\s+(?:a total of\s+|data from\s+|only\s+)?(\d[\d,]*)\s+(?:eligible\s+)?' + UNIT2,
            r'\b(\d[\d,]*)\s+' + UNIT2 + NOSENT + r'\b(?:were|was|met)\b' + NOSENT + r'\b(?:included|eligible|inclusion)',
            r'\b(\d[\d,]*)\s+included\s+' + UNIT2,
            r'\bfound\s+(?:only\s+)?(\d[\d,]*)\s+' + UNIT2]
    for pat in pats:
        for m in re.finditer(pat, t, re.I):
            pre = t[max(0, m.start() - 25):m.start() + 40].lower()
            if re.search(r'\b(additional|new|further|more)\b', pre): continue   # incremento de atualização não é o total
            ks.append(int(m.group(1).replace(',', '')))
    return max(ks) if ks else None
def oa_free(doi=None, pmid=None):
    key = f'doi:{doi}' if doi else f'pmid:{pmid}'
    c, out = get(f'https://api.openalex.org/works/{key}?select=open_access,ids', tries=2)
    if c != 200: return None
    try: d = json.loads(out)
    except Exception: return None
    return (d.get('open_access') or {}).get('oa_status') in ('gold', 'hybrid', 'bronze', 'diamond') or bool((d.get('ids') or {}).get('pmcid'))
def xml_checks(x):
    kmax = 0
    for t in re.findall(r'<table-wrap[^>]*>(.*?)</table-wrap>', x, re.S):
        if re.search(r'<label>Summary of findings', t):
            for k in re.findall(r'\((\d+)\s+(?:RCTs?|studies|study|trials?)\)', re.sub('<[^>]+>', ' ', t)): kmax = max(kmax, int(k))
    body = re.sub(r'<[^>]+>', '', x)
    supp = len(re.findall(r'Analys[ie]s\s+\d+\.\d+[^.;)]{0,40}?\bin\s+Supplementary\s+material', body, re.I))
    refs = {}
    for rid, b in re.findall(r'<ref id="[^"]*-bib-(\d+)">(.*?)</ref>', x, re.S):
        doi = re.findall(r'ext-link-type="doi" xlink:href="([^"]+)"', b)
        pm = [a or c for a, c in re.findall(r'ext-link-type="pubmed" xlink:href="(\d+)"|PUBMED: (\d+)', b)]
        refs[int(rid)] = (doi[0] if doi else None, pm[0] if pm else None)
    srefs = {}
    for name, nums in re.findall(r'([A-Z][A-Za-z\'\-]+(?: [A-Z][A-Za-z\'\-]+)? (?:19|20)\d\d[a-z]?) \[(\d+(?:\s*[,–-]\s*\d+)*)\]', body):
        ns = set()
        for part in re.split(r'\s*,\s*', nums):
            if re.search(r'[–-]', part):
                a, b2 = re.split(r'\s*[–-]\s*', part); ns.update(range(int(a), int(b2) + 1))
            else: ns.add(int(part))
        srefs.setdefault(name, set()).update(ns)
    free = 0; unknown = 0
    for name, ns in srefs.items():
        res = []
        for n in sorted(ns)[:6]:
            doi, pm = refs.get(n, (None, None))
            if not (doi or pm): continue
            r = oa_free(doi=doi) if doi else oa_free(pmid=pm); time.sleep(0.15); res.append(r)
            if r: break
        if any(res): free += 1
        elif None in res: unknown += 1
    return kmax, len(srefs), free, unknown, supp
for line in sys.stdin:
    p = line.split()
    if len(p) < 3: continue
    rot, pmid, doi = p[0], p[1], p[2]
    c, out = get(f'https://api.openalex.org/works/doi:{doi}?select=ids,abstract_inverted_index')
    if c != 200:
        print(f'{rot} | ERRO OpenAlex HTTP {c} | veredito=ERRO', flush=True); continue
    d = json.loads(out); inv = d.get('abstract_inverted_index') or {}
    txt = ' '.join(w for _, w in sorted((q, w) for w, ps in inv.items() for q in ps))
    kinc = included_count(txt) if txt else None
    pmcid = ((d.get('ids') or {}).get('pmcid') or '').rstrip('/').split('/')[-1]
    if pmcid and not pmcid.upper().startswith('PMC'): pmcid = 'PMC' + pmcid
    xs = 'sem PMCID'; kmax = nst = free = unk = supp = None
    if pmcid:
        c2, x = get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML')
        if c2 == 200 and len(x) > 5000:
            kmax, nst, free, unk, supp = xml_checks(x); xs = 'XML aberto'
        else: xs = f'XML indisponível (HTTP {c2})'
    if kinc is not None and kinc < 3: v = 'EXCLUI-E2'
    elif kmax is not None and 1 <= kmax <= 2: v = 'EXCLUI-E2'
    elif supp: v = 'EXCLUI-E5'
    elif free is not None and nst and kinc is not None and nst >= kinc and free + unk < 3: v = 'EXCLUI-E4'   # só se o mapeamento cobre todos os incluídos
    else: v = 'PEDIR-PDF'
    det = f'k_incluídos_resumo={kinc if kinc is not None else "?"} | {xs}'
    if kmax is not None: det += f' | kmax_SoF={kmax} | estudos citados={nst} | gratuitos={free} (indeterminados={unk}) | sinal_suplementar={supp}'
    print(f'{rot} {pmcid or "-"} | {det} | veredito={v}', flush=True)
    time.sleep(0.5)
