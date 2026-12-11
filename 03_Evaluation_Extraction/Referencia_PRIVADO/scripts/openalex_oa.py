"""Consulta o OpenAlex (api.openalex.org) por PMID e informa a situação de acesso aberto (D-034)."""
import json, subprocess, sys, time
for linha in sys.stdin:
    linha = linha.strip()
    if not linha: continue
    rot, pmid = [x.strip() for x in linha.split('||')]
    out = subprocess.run(['curl', '-s', '-m', '60', '--cacert', '/root/.ccr/ca-bundle.crt',
                          f'https://api.openalex.org/works/pmid:{pmid}?select=doi,title,open_access,primary_location,publication_year'],
                         capture_output=True, text=True).stdout
    try:
        d = json.loads(out); oa = d.get('open_access') or {}
        pl = (d.get('primary_location') or {})
        print(f"{rot:22s} PMID {pmid:9s} oa_status={oa.get('oa_status')!s:7s} is_oa={oa.get('is_oa')} | {(d.get('title') or '')[:70]}")
    except Exception as e:
        print(f"{rot:22s} PMID {pmid:9s} ERRO {out[:80]}")
    time.sleep(0.3)
