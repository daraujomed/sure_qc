"""SURE-QC — cálculo de tamanho amostral v0.1 (2026-12-11). Não usa nenhum dado da referência.

Hipótese principal (D-015): a condução individual com SURE-QC (camada H2) erra menos que a condução
individual sem controles (camada H0). Unidade: par ensaio x desfecho. "Erro" = o par tem pelo menos
um número diferente da referência R, depois da adjudicação na fonte.
Desenho pareado: os mesmos pares passam por H0 e depois por H2. Teste: McNemar exato bicaudal, alfa 0,05.
  p0  = proporção de pares com erro em H0
  cor = fração dos erros de H0 que o H2 corrige -> p10 = p0*cor (errado em H0, certo em H2)
  p01 = proporção de pares certos em H0 que o H2 torna errados (desfecho de segurança, D-029)
"""
from math import comb, sqrt, log, exp
from statistics import NormalDist
Z = NormalDist().inv_cdf

def n_connor(p10, p01, alpha=0.05, power=0.80):
    psi, d = p10 + p01, p10 - p01
    return (Z(1 - alpha / 2) * sqrt(psi) + Z(power) * sqrt(psi - d * d)) ** 2 / d ** 2

def pbin(k, n, p): return comb(n, k) * p ** k * (1 - p) ** (n - k)

def mcnemar_exact_p(b, m):
    # bicaudal: 2 x menor cauda da Binomial(m, 0,5)
    t = min(b, m - b)
    return min(1.0, 2 * sum(comb(m, i) for i in range(t + 1)) / 2 ** m)

def power_exact(n, p10, p01, alpha=0.05):
    psi = p10 + p01; q = p10 / psi; pw = 0.0
    for m in range(n + 1):
        pm = pbin(m, n, psi)
        if pm < 1e-12 or m == 0: continue
        pw += pm * sum(pbin(b, m, q) for b in range(m + 1) if mcnemar_exact_p(b, m) < alpha and b > m - b)
    return pw

def n_exact(p10, p01, target=0.80, nmax=600):
    for n in range(5, nmax + 1):
        if power_exact(n, p10, p01) >= target: return n
    return None

P01 = 0.01
print(f'== Tamanho para 80% de poder (McNemar exato, alfa 0,05 bicaudal), p01 = {P01:.2f}')
print('p0(H0)  corrige  p10    n_aprox(Connor)  n_exato  poder_com_30  poder_com_9')
for p0 in (0.15, 0.25, 0.35):
    for cor in (0.4, 0.6, 0.8):
        p10 = p0 * cor
        print(f'{p0:5.2f}   {cor:5.1f}   {p10:5.3f}   {n_connor(p10, P01):8.0f}         {n_exact(p10, P01)!s:>5}    '
              f'{power_exact(30, p10, P01):6.0%}       {power_exact(9, p10, P01):6.0%}')

print('\n== Regra do três (só ilustração de precisão; supõe zero erros e itens independentes)')
for n in (48, 150):
    print(f'n={n:4d} itens, 0 erros: limite superior IC95% exato = {1 - 0.05 ** (1 / n):.1%} | regra do três 3/n = {3 / n:.1%}')
