# Consulta o oa_status do OpenAlex por DOI (D-056). Uso: python3 -I oa_por_doi.py entrada.tsv saida.tsv
# entrada: TSV com colunas ordem, pmid, doi, protocolo(True/False), ...; só consulta os que não são protocolo.
# Falha de acesso é registrada como ERRO, nunca como exclusão (D-042).
import sys,json,time,urllib.request,urllib.error
def get(doi):
    url='https://api.openalex.org/works/doi:'+doi
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'sure-qc-research-script'}),timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429,500,502,503): time.sleep(2**k); continue
            return {'_erro':e.code}
        except Exception as e:
            time.sleep(2**k); err=str(e)
    return {'_erro':'rede'}
out=[]
for l in open(sys.argv[1]):
    c=l.rstrip('\n').split('\t')
    if c[3]=='True': out.append(c[:3]+['protocolo','','']); continue
    w=get(c[2])
    if '_erro' in w: out.append(c[:3]+['ERRO',str(w['_erro']),'']); continue
    oa=w.get('open_access') or {}
    out.append(c[:3]+['revisão',str(oa.get('oa_status')),str(w.get('publication_date'))])
    time.sleep(0.3)
open(sys.argv[2],'w').write(''.join('\t'.join(o)+'\n' for o in out))
for o in out: print(o[0],o[2][-14:],o[3],o[4])
