"""SURE-QC — tamanho amostral v0.3 (2026-12-11, D-046). Não usa nenhum dado da referência.
Objetivo: mostrar como o tamanho depende da MENOR MELHORA RELEVANTE (decisão do pesquisador, não suposição),
para valores plausíveis do parâmetro de incômodo p0 (que será ESTIMADO no piloto interno, não suposto).
Melhora relevante = redução relativa líquida R dos pares com erro: p10 - p01 = R * p0, com p01 = 0,01.
Teste: McNemar exato bicaudal, alfa 0,05, poder 80%. Sem ajuste por agrupamento (o CCI também será estimado)."""
from math import comb, sqrt, ceil
from statistics import NormalDist
Z = NormalDist().inv_cdf
def n_connor(p10, p01, a=0.05, pw=0.80):
    psi, d = p10 + p01, p10 - p01
    return (Z(1 - a / 2) * sqrt(psi) + Z(pw) * sqrt(psi - d * d)) ** 2 / d ** 2
def pbin(k, n, p): return comb(n, k) * p ** k * (1 - p) ** (n - k)
def crit(m, a=0.05):
    # menor b (b > m/2) com p exato bicaudal < a
    for b in range(m // 2 + 1, m + 1):
        t = m - b
        if min(1.0, 2 * sum(comb(m, i) for i in range(t + 1)) / 2 ** m) < a: return b
    return None
def power_exact(n, p10, p01):
    psi = p10 + p01; q = p10 / psi; pw = 0.0
    for m in range(1, n + 1):
        pm = pbin(m, n, psi)
        if pm < 1e-13: continue
        c = crit(m)
        if c is None: continue
        pw += pm * sum(pbin(b, m, q) for b in range(c, m + 1))
    return pw
def n_exact(p10, p01):
    n = int(0.9 * n_connor(p10, p01))
    while power_exact(n, p10, p01) < 0.80: n += 1
    return n
P01 = 0.01
print('Pares necessários (sem agrupamento) por menor melhora relevante R e erro em H0 (p0)')
print('R (redução relativa)   p0=0,15   p0=0,25   p0=0,35')
for R in (0.20, 0.33, 0.50):
    row = []
    for p0 in (0.15, 0.25, 0.35):
        row.append(n_exact(p0 * R + P01, P01))
    print(f'{R:>5.0%}                  {row[0]:>6}    {row[1]:>6}    {row[2]:>6}')
