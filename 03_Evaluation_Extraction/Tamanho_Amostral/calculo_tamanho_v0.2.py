"""SURE-QC — tamanho amostral v0.2 (2026-12-11, D-043): estudo CONFIRMATÓRIO escolhido pelo pesquisador.
Base: v0.1 (McNemar exato bicaudal, alfa 0,05, poder 80%), cenário central: p0 = 0,25 (pares com erro em H0),
H2 corrige 60% desses erros (p10 = 0,15) e torna errados 1% dos pares certos (p01 = 0,01) -> n = 64 pares.
Ajuste pelo agrupamento (pares dentro de revisões): efeito de desenho DE = 1 + (m - 1) * CCI,
m = média de pares por revisão de avaliação, CCI = correlação intraclasse suposta (não há dado para estimá-la).
Não usa nenhum dado da referência."""
import math
n0 = 64
m_obs = (6 + 3) / 2          # pares por revisão nas 2 revisões de avaliação já selecionadas
print(f'n sem agrupamento (v0.1, cenário central) = {n0}; m observado = {m_obs}')
print('CCI    m=4,5: DE   n_ajustado')
for icc in (0.0, 0.05, 0.10, 0.20):
    de = 1 + (m_obs - 1) * icc
    print(f'{icc:4.2f}        {de:5.3f}   {math.ceil(n0 * de)}')
