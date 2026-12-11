import re
doi={}
for l in open('/home/user/sure_qc/03_Evaluation_Extraction/Selecao_PRIVADO/entradas_prefiltro/janela_principal_37_gratuitas.tsv'):
    c=l.rstrip('\n').split('\t'); doi[c[0]]=c[2]
ped=[]
for l in open('/home/user/sure_qc/03_Evaluation_Extraction/Selecao_PRIVADO/15_prefiltro_v2.1_janela_principal_saida.txt'):
    p=l.split()[0]
    ped.append(p)  # D-056: 31 PEDIR-PDF + 2 EXCLUI-E2 revertidas na conferência manual (P35, P182)
codes=sorted((re.search(r'cd\d{6}(\.pub\d+)?',doi[p],re.I).group(0).upper().replace('.PUB','.pub'),p) for p in ped)
L=['SURE-QC — lote 4: PDFs da janela principal (pós-corte), em ordem de código CD.',
   'Instruções: baixar sem abrir e enviar pelo GitHub, como no envio anterior (D-051). Estes vêm antes dos 77 já enviados na ordem do estudo.','']
L+=[f'https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.{c}/pdf/full' for c,p in codes]
open('/home/user/sure_qc/03_Evaluation_Extraction/Lote4_janela_principal_links.txt','w').write('\n'.join(L)+'\n')
open('/home/user/sure_qc/03_Evaluation_Extraction/Selecao_PRIVADO/16_lote4_ordem.md','w').write('# Lote 4 — janela principal, candidatas PEDIR-PDF na ordem sorteada (PRIVADO)\n\n| Ordem | DOI |\n|---|---|\n'+''.join(f'| {p} | {doi[p]} |\n' for p in sorted(ped,key=lambda x:int(x[1:]))))
print(len(ped))
