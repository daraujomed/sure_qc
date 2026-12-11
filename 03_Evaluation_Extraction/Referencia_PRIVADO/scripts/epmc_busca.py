"""Busca no Europe PMC (API REST em www.ebi.ac.uk) artigos de um ensaio por autor, ano e tema,
e informa título, periódico, PMCID e situação de acesso aberto. Não lê resultados."""
import json, subprocess, sys, urllib.parse, time
def busca(q, n=6):
    url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urllib.parse.urlencode(
        {'query': q, 'resultType': 'core', 'format': 'json', 'pageSize': n})
    for k in range(4):
        out = subprocess.run(['curl', '-s', '-m', '60', '--cacert', '/root/.ccr/ca-bundle.crt', url],
                             capture_output=True, text=True).stdout
        try: return json.loads(out)['resultList']['result']
        except Exception: time.sleep(2 * (k + 1))
    return []
if __name__ == '__main__':
    for linha in sys.stdin:
        linha = linha.strip()
        if not linha: continue
        rotulo, q = linha.split('||')
        print('==', rotulo.strip(), '| query:', q.strip())
        for r in busca(q.strip()):
            fr = [u.get('availabilityCode') for u in r.get('fullTextUrlList', {}).get('fullTextUrl', [])]
            print('   ', r.get('pubYear'), '|', (r.get('journalTitle') or r.get('bookOrReportDetails', {}).get('publisher', ''))[:30],
                  '|', r.get('pmid'), r.get('pmcid'), 'OA=' + str(r.get('isOpenAccess')), 'free=' + str('F' in fr or 'OA' in fr),
                  '|', (r.get('title') or '')[:95])
        time.sleep(0.5)
