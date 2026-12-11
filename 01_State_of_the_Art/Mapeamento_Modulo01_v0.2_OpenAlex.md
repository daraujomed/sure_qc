# SURE-QC — Módulo 01: mapeamento, rodada 2 (OpenAlex)

**Versão:** 0.2 · **Data:** 2026-12-10 (BRT) · **Complementa:** `Mapeamento_Modulo01_v0.1.md`, que fica preservado sem alterações
**Fonte:** API do OpenAlex (gratuita; cobre periódicos, preprints como medRxiv, Research Square, arXiv e OSF, além de anais de computação). Seleção pelo título e, quando disponível, pelo resumo. Nenhum texto completo foi lido.
**Scripts e saídas brutas:** guardados na área temporária do assistente; devem ser copiados para `02_Search_Strategies/` quando a estrutura definitiva for criada.

---

## 1. Buscas (OpenAlex, campo título e resumo, 2023 em diante)

| # | Busca | Total |
|---|---|---|
| Q1 | (single reviewer OR single-reviewer OR single screening OR one reviewer OR solo reviewer) AND (LLM OR GPT OR ChatGPT OR artificial intelligence OR machine learning) | 338 |
| Q2 | (second reviewer OR secondary reviewer OR independent reviewer OR replace OR replacing) AND (LLM OR GPT) AND systematic review | 301 |
| Q3 | (LLM OR GPT) AND (title and abstract screening OR abstract screening OR citation screening) | 514 |
| Q4 | (LLM OR GPT) AND data extraction AND (systematic review OR meta-analysis) | 523 |
| Q5 | (LLM OR GPT) AND (risk of bias OR RoB 2) | 607 |
| Q6 | "SURE-QC" (sem filtro de data) | **0** |
| Q7 | (LLM OR GPT) AND (full-text screening OR full-text eligibility) | 222 |

Em cada busca, só os 50 primeiros resultados por relevância foram examinados.

---

## 2. ⚠️ Correção do v0.1: a lacuna estava superestimada

O v0.1 (só PubMed) concluiu que "nenhum estudo avalia um único revisor humano + LLM". **Essa conclusão está errada.** O OpenAlex localizou estudos e registros diretamente sobre o tema:

| Estudo | Tipo | O que faz | Sobreposição com o SURE-QC |
|---|---|---|---|
| **Devane D, Byrne P, Saif-Ur-Rahman KM, Vanleeuw L et al., 2026.** *One reviewer plus a large language model compared with two reviewers for selecting reviews in a rapid overview of reviews.* Zenodo, 26/11/2026 — doi:10.5281/zenodo.24564107 | Provável estudo dentro de revisão (grupo da Cochrane Irlanda); resumo indisponível | Compara um revisor + LLM com dois revisores na seleção | **Alta** (triagem; overview de revisões) |
| **Fontelo P, 2026.** *Can a Large Language Model Serve as the Missing Second Reviewer? Prominence Bias, Retrieval Effects, and a Confidence-Fabrication Gap…* Research Square (preprint) — doi:10.21203/rs.3.rs-10475119/v1 | Preprint; um único autor; Claude; 2 meta-análises | **Motivação idêntica:** revisões com autor único. O LLM encontrou 4 erros reais numa meta-análise publicada, mas **fabricou** uma inconsistência. A linguagem de confiança do modelo não separou acertos de fabricações. Sensibilidade autônoma de 56%, ou 88% com busca, com **viés de proeminência** (perde ensaios menores e mais antigos). Conclusão: o LLM é complementar, não substituto. | **Alta** na motivação; o estudo é pequeno (n = 2) |
| **Andersen TH et al., 2025.** *Using AI Tools as Second Reviewers for Data Extraction…* *Cochrane Evid Synth Methods* — doi:10.1002/cesm.70036 | Estudo metodológico, 3 revisões, 30 artigos | Elicit e ChatGPT tiveram F1 de cerca de 90% contra a extração humana dupla; 4% de confabulações. **Propõe substituir o segundo extrator humano pela IA.** | **Alta** (extração) |
| **Landschaft A et al., 2024.** *…an additional GPT-4-based reviewer in PRISMA-based medical systematic literature reviews.* *Int J Med Inform* — doi:10.1016/j.ijmedinf.2024.105531 | Estudo de caso | GPT-4 como revisor complementar: kappa acima de 0,9 na triagem; concordância menor na extração | Média |
| **Khraisha Q et al., 2024.** *Can large language models replace humans in systematic reviews?* *Res Synth Methods* — doi:10.1002/jrsm.1715 | Pré-registrado; 446 citações | GPT-4 sem humano no circuito. Corrigindo o acaso e o desbalanceamento, o desempenho caiu. | Média (referência metodológica) |
| *How accurate is accurate enough? A systematic review and meta-analysis of data-extraction errors by LLMs and human reviewers, **with a simulation of their consequences for Cochrane meta-analyses*** — OSF, 2026 | Registro ou protocolo | **Propagação dos erros de extração para meta-análises Cochrane** | **Alta** (era um dos diferenciais do SURE-QC) |
| *Updated Approach to Error Rates in Systematic Review Screening: Integrating Active Learning, LLMs, and Full-Text Screening Data* — PsyArXiv, 2026 — doi:10.31234/osf.io/r3m2d_v1 | Preprint | Taxas de erro na triagem combinando ML e LLM | Média |
| *What level of automation is "good enough"? A benchmark of LLMs for meta-analysis data extraction* — *Res Synth Methods*, 2026 — doi:10.1017/rsm.2025.10066 | Benchmark | Limiares de suficiência para a extração | Média (útil para critérios de seguir ou parar) |
| *Human-AI collaboration enhances the performance of LLMs in risk of bias assessment* — *BMC Med Res Methodol*, 2026 — doi:10.1186/s12874-025-02763-3 | Estudo metodológico | Colaboração humano-IA no risco de viés | Média |
| *Integrating LLMs in systematic reviews: a framework and case study using ROBINS-I* — *BMJ EBM*, 2024 — doi:10.1136/bmjebm-2023-112597 | Framework e estudo de caso | Outro "framework" com LLM | Média |
| *Using a LLM as a third reviewer to augment dual human full-text screening* — *KSSTA*, 2026 — doi:10.1002/ksa.70462 | Estudo | LLM como terceiro revisor numa equipe dupla | Baixa (pressupõe dois humanos) |
| *Can AI Serve as a Second Screener? Human and AI Full Text Screening Performance Comparison* — OSF, 2025 — doi:10.17605/osf.io/kg8vy | Registro | IA como segunda avaliadora no texto completo | Média |

### 2.1 Síntese abrangente identificada

**AHRQ, 2026.** *Artificial Intelligence and Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map, 2026 Review Update.* Revisão viva com **168 estudos** até abril de 2026. Achados principais:
- A triagem autônoma de resumos por um único LLM está melhorando (Claude, DeepSeek e Gemini foram os mais consistentes).
- Extração: acurácia mediana de 88% em dados descritivos, mas só **54% em resultados**.
- Risco de viés: concordância inconsistente.
- **Limitações declaradas do campo:** "*absence of standardized evaluation frameworks*", referências ruidosas (listas de inclusão de revisões publicadas) e "*inconsistent reporting of model versions and prompts*".
- "*The performance trajectory across model generations is rapid, which limits the half-life of any specific finding.*"

---

## 3. Matriz de lacunas revisada (v0.2)

| Etapa | Revisor único + LLM (verificador) | Impacto na meta-análise | Situação para o SURE-QC |
|---|---|---|---|
| Triagem de título e resumo | ●● (Devane 2026; Affengruber, protocolo com ML; vários com equipe dupla) | ● | **Disputada.** Um estudo isolado só de triagem teria contribuição incremental. |
| Texto completo | ● (registros OSF 2025–2026) | ○ | Pouco estudada, mas com registros em andamento |
| Extração | ●● (Andersen 2025; Gartlehner 2025; Fontelo 2026) | ● (simulação Cochrane registrada no OSF) | **Disputada** |
| Risco de viés | ● (colaboração humano-IA, 2026) | ○ | Evidência desfavorável à IA autônoma |
| **Fluxo completo, integrado e operacional para revisor único, com regras pré-especificadas, critérios de seguir ou parar e relato padronizado** | **○ não localizado** | **○** | **Lacuna remanescente mais defensável** |

---

## 4. Implicações para o posicionamento (para decisão do pesquisador)

1. **A pergunta "um LLM serve como segundo revisor?" deixou de ser inédita.** Dezenas de grupos a estudam, alguns muito influentes (Cochrane Áustria, Cochrane Irlanda, AHRQ, ISPOR).
2. **O que ainda não foi localizado** é a camada de integração: um **protocolo operacional padronizado para quem conduz sozinho**, que:
   - converte a evidência dispersa (cerca de 170 estudos) em regras por etapa (R1 a R7 e as próximas);
   - define o que é permitido, recomendado ou contraindicado em cada etapa, conforme a maturidade da evidência;
   - impõe registro e relato padronizados (modelo, versão, prompt, saída bruta, divergências), respondendo diretamente às limitações que o AHRQ apontou;
   - inclui critérios explícitos de não aplicabilidade;
   - é testado empiricamente em pelo menos uma etapa, de modo que o framework não seja só conceitual, diferentemente de Shen (2025).
3. **Risco de obsolescência:** o próprio AHRQ observa que os resultados envelhecem rápido. Um framework **independente de modelo**, com um **procedimento de qualificação local** (validar o LLM na sua própria pergunta antes de usar), envelhece menos que um benchmark de modelo específico. Esse pode ser o diferencial técnico mais forte.

---

## 5. Leituras obrigatórias atualizadas (todas de acesso aberto, sem necessidade de vínculo institucional)

| Prioridade | Texto | Onde |
|---|---|---|
| 1 | Devane et al., 2026 | zenodo.org/records/24564107 |
| 2 | Fontelo, 2026 | Research Square (doi:10.21203/rs.3.rs-10475119/v1) |
| 3 | AHRQ, 2026 (evidence map) | NCBI Bookshelf ou effectivehealthcare.ahrq.gov |
| 4 | "How accurate is accurate enough?" | OSF (buscar o título) |
| 5 | Andersen et al., 2025 | *CESM* (acesso aberto) — doi:10.1002/cesm.70036 |
| 6 | Gartlehner et al., 2025, *Ann Intern Med* | O pesquisador informou ter acesso |
| 7 | Fleurence et al., 2026, ISPOR | O pesquisador informou ter acesso |
| 8 | Affengruber et al., 2026 (protocolo) | PMC12866299 |

O assistente não acessa zenodo.org, osf.io nem researchsquare.com neste ambiente. O pesquisador pode baixar os PDFs gratuitamente e enviá-los na conversa.
