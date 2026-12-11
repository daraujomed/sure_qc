"""Triagem E5 e tipo (D-058): converte cada PDF em texto (layout e bruto) e conta sinais de gráficos de floresta
no PDF, SEM exibir números de resultado. Uso: python3 -I triagem_e5_tipo.py CD1 CD2 ... > saida.tsv"""
import re, sys, subprocess, os
B = '/home/user/SURE-QC/03_Evaluation_Extraction/Referencia_PRIVADO'
print('codigo\ttipo\tstudy_or_subgroup\tforest_plot\tanalysis_captions\tsupl_analyses\tformato')
for cd in sys.argv[1:]:
    pdf = f'{B}/fontes_revisoes/{cd}.pdf'
    lay, raw = f'{B}/texto_pdf/{cd}.txt', f'{B}/texto_pdf/{cd}_bruto.txt'
    if not os.path.exists(lay): subprocess.run(['pdftotext', '-layout', pdf, lay], timeout=300)
    if not os.path.exists(raw): subprocess.run(['pdftotext', pdf, raw], timeout=300)
    L = open(lay, encoding='utf-8', errors='replace').read(); R = open(raw, encoding='utf-8', errors='replace').read()
    tipo = re.search(r'\[(Intervention Review|Overview of Reviews|Diagnostic Test Accuracy Review|Prognosis Review|Methodology Review|Qualitative Review|Review)[^\]]*\]', R[:20000])
    sos = L.count('Study or Subgroup') + L.count('Study or subgroup')
    fp = len(re.findall(r'forest plot', R, re.I))
    cap = len(set(re.findall(r'Analysis (\d+\.\d+)\. Comparison', R)))
    supl = 1 if re.search(r'Supplementary material \d+\s+Analyses', R) else 0
    fmt = 'novo' if re.search(r'^RATIONALE', R[:60000], re.M) or 'Supplementary material' in R else 'antigo'
    print(f'{cd}\t{tipo.group(1) if tipo else "?"}\t{sos}\t{fp}\t{cap}\t{supl}\t{fmt}', flush=True)
