"""Mostra, para ensaios escolhidos de uma revisão já examinada, as referências (dígitos mascarados) e o acesso.
Uso: python3 -I detalhe_ensaios.py CDxxxxxx "Nome 2000" "Outro 2012" ..."""
import json,re,sys
B='/home/user/SURE-QC/03_Evaluation_Extraction/Referencia_PRIVADO'
sys.argv=[a for a in sys.argv]
d=json.load(open(f'{B}/exame/{sys.argv[1]}.json'))
est={e[0]:e for f in d['florestas'] for e in f['estudos']}
for n in sys.argv[2:]:
    e=est.get(n); print(f'- {n}: {e[1:] if e else "não encontrado"}')
