# Etapa 1 da ampliação (D-036): código executado em 2026-12-11 07:08 UTC (04:08 BRT),
# recuperado literalmente do registro da sessão em 2026-12-11 (D-054) e salvo aqui para reprodutibilidade.
# Executar dentro de 03_Evaluation_Extraction/Selecao_PRIVADO/. Entrada: instantâneo do OpenAlex
# salvo em Selecao_PRIVADO/08b_openalex_instantaneo_2026-12-11.json (o original estava no scratchpad da sessão).
# Limitação conhecida (D-054): o filtro de tipo usa termos do título; não pega "overview", "qualitative" nem o prefixo ".ed" do DOI.
import json,re,sys
SNAP=sys.argv[1] if len(sys.argv)>1 else '08b_openalex_instantaneo_2026-12-11.json'
res=json.load(open(SNAP))
order=[l.split('\t') for l in open('08_ampliacao_embaralhados.txt').read().split('\n') if l]
excl_title=re.compile(r'diagnos|accuracy|prognostic|tests? for|electroencephalograph|call to action|network meta',re.I)
L=["# Ampliação (2025-01-01 a 2026-04-30) — etapa 1 — registro PRIVADO","",
"Busca: PubMed, mesma estratégia, 2025/01/01:2026/04/30[dp], em 2026-12-11: 539 registros. Situação de acesso e início do resumo: OpenAlex (api.openalex.org), em 2026-12-11.",
"E5 (etapa 1): passa se `oa_status` ∈ {gold, hybrid, bronze, diamond} (gratuito no site da Cochrane Library); 'green' isolado e sem status não passam. Protocolo: resumo começa com 'This is a protocol'.","",
"| Ordem | PMID | DOI | OA | Título | Etapa 1 |","|---|---|---|---|---|---|"]
for pos,p in order:
    x=res[p]; ab=(x['abs'] or '').lower(); t=(x['title'] or '')
    if 'protocol' in ab[:60]: st='excluído: protocolo'
    elif x['oa'] not in ('gold','hybrid','bronze','diamond'): st='excluído (E5): não gratuito no editor'
    elif excl_title.search(t): st='excluído: tipo (DTA/prognóstico/NMA/editorial)'
    else: st='segue'
    L.append(f"| {pos} | {p} | {(x['doi'] or '').replace('https://doi.org/','')} | {x['oa']} | {t[:100]} | {st} |")
open('09_ampliacao_etapa1.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
import collections; print(collections.Counter(l.rsplit('|',2)[1].strip() for l in L[7:]))
