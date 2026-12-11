# SURE-QC — Matriz de equivalência funcional

**Versão:** 0.1 (rascunho de trabalho) · **Data:** 2026-12-10 (BRT)
**Base de decisão:** D-013 (produto = protocolo de condução individual), D-014 (funções F1 a F3), D-015 (aproximação com distância medida)
**Fontes normativas:** cópias textuais de cochrane.org salvas em `Sources/Cochrane_2026-12-10/`
**Limitação:** a evidência empírica citada foi lida **apenas pelo título e resumo**, salvo indicação. Os textos completos estão pendentes.

---

## 0. Fundamento: as funções F1 a F3 estão no próprio texto da Cochrane

As três funções adotadas no D-014 não foram inventadas. Elas reproduzem a justificativa declarada da própria Cochrane:

> **MECIR C39, C46 e C53 (justificativa comum):** *"Duplicating the [study selection / data extraction / risk-of-bias assessment] process reduces both **the risk of making mistakes** and the possibility that [it] is **influenced by a single person's biases**."*
> → **F1** (erros) e **F2** (vieses de uma única pessoa).

> **Handbook, cap. 4 (pilotagem):** *"The pilot test can be used to refine and clarify the eligibility criteria, train the people who will be applying them and ensure that the criteria can be **applied consistently** by more than one person."*
> → **F3** (calibração).

O Handbook também reconhece explicitamente a direção do SURE-QC:

> **Handbook, cap. 4:** *"Opportunities for screening efficiencies seem likely to become available through promising developments in **single human screening in combination with machine learning approaches** (O'Mara-Eves et al 2015)."*

**Consequência para o artigo:** a seção de métodos pode afirmar que cada mecanismo do SURE-QC foi desenhado para cumprir as funções que a própria Cochrane atribui à duplicidade.

---

## 1. O que a Cochrane exige em cada etapa (texto verificado em 2026-12-10)

| Etapa | Norma MECIR | Nível | Exigência (literal) |
|---|---|---|---|
| Triagem de títulos e resumos | C39 (nota) | **Desejável, não obrigatório** | *"It is desirable, but not mandatory, that two people undertake this initial screening, working independently."* Handbook, cap. 4: *"…it is acceptable that this initial screening of titles and abstracts is undertaken by only one person."* |
| Elegibilidade no texto completo | C39 | **Obrigatório** | *"Use (at least) two people working independently to determine whether each study meets the eligibility criteria, and define in advance the process for resolving disagreements."* |
| Formulário de extração | C43 | Obrigatório | *"Use a data collection form which has been piloted."* (pode ser cumprido sozinho) |
| Extração das características dos estudos | C45 | **Altamente desejável** | Duas pessoas, de forma independente. *"Dual data extraction may be less important for study characteristics than it is for outcome data."* |
| Extração dos dados de desfecho | C46 | **Obrigatório** | Duas pessoas, de forma independente. *"…particularly important for outcome data, which feed directly into syntheses of the evidence, and hence to the conclusions of the review."* |
| Risco de viés | C53 | **Obrigatório** | *"Use (at least) two people working independently to apply the risk-of-bias tool to each included study…"* |
| Justificativa e fonte do risco de viés | C54 e C55 | Obrigatório | Justificar cada julgamento e registrar a fonte (citação textual etc.). Pode ser cumprido sozinho e fortalece a auditabilidade. |

### 1.1 Mapa de criticidade (achado importante)

| Etapa | Distância normativa da condução individual em relação à Cochrane |
|---|---|
| Triagem de títulos e resumos | **Nenhuma**: revisor único é aceitável. |
| Características dos estudos | Pequena (altamente desejável) |
| **Elegibilidade no texto completo** | **Crítica (obrigatório)** |
| **Dados de desfecho** | **Crítica (obrigatório; afeta diretamente a meta-análise)** |
| **Risco de viés** | **Crítica (obrigatório)** |

➡️ **O núcleo do SURE-QC está nas três etapas obrigatórias.** Isso afeta o D-010 (ver seção 6).

---

## 2. Legenda

- **Funções:** F1 erros aleatórios · F2 vieses idiossincráticos · F3 calibração
- **Cobertura da função:** ● alta · ◐ parcial · ○ nenhuma
- **Maturidade** (Memorial, seção 7.2):
  - **RE** = recomendação existente (Cochrane, RAISE, ISPOR)
  - **AS** = adaptação sustentada por evidência empírica
  - **PE** = proposta experimental a avaliar

---

## 3. Módulo de seleção (triagem + elegibilidade no texto completo; MECIR C39)

### 3.1 Mecanismos candidatos

| ID | Mecanismo | F1 | F2 | F3 | Evidência (provisória) | Maturidade |
|---|---|---|---|---|---|---|
| **S1** | **Verificação independente por LLM**: o LLM aplica os mesmos critérios escritos a todos os registros, sem acesso às decisões humanas. | ● | ◐ | ○ | Triagem: AHRQ 2026 (revisão viva, 168 estudos); ISPOR 2026 (apoia triagem de alta sensibilidade com humano no circuito); Matsui 2024; Oami 2025; Khraisha 2024; Devane 2026 (SWAR comparativo, resultados a ler); Affengruber 2026 (protocolo, ML clássico). Texto completo: Khraisha 2024 (desempenho mais robusto com prompts confiáveis); ISPOR 2026 (evidência "condicional"). | Triagem: **AS** · Texto completo: **PE** |
| **S2** | **Mascaramento**: o LLM nunca recebe a decisão humana; a comparação é feita por script depois das duas classificações. | — | ◐ | — | Dogra 2025: modelos adotam o rótulo humano quando a divergência é enquadrada como "LLM versus humano" (viés de autoridade). | **AS** |
| **S3** | **Regra de união**: o registro avança se o humano **ou** o LLM o incluírem; na dúvida, inclui. Divergências na elegibilidade final são resolvidas pelo humano com nova consulta à fonte e justificativa escrita. | ● | ◐ | — | Lógica da triagem em dupla (a divergência avança); Gartlehner 2020 (dupla com sensibilidade de 97,5%; a regra de agregação usada precisa ser confirmada no texto completo); Memorial, seção 8.2. | **AS** |
| **S4** | **Critérios operacionalizados + piloto com o LLM como segundo aplicador**: um único documento de critérios serve ao humano e é o prompt do LLM. Num piloto, as divergências revelam ambiguidades no texto, que é refinado **antes** da triagem formal e então congelado. | ◐ | ◐ | ● | Handbook, cap. 4: piloto com 6 a 8 artigos para garantir aplicação consistente "por mais de uma pessoa". Usar o LLM como segundo aplicador é uma adaptação nova. | Piloto: **RE**; LLM como aplicador: **PE** |
| **S5** | **Qualificação local do LLM** (independente de modelo): antes do uso formal, o LLM precisa (a) incluir 100% de um *seed set* de estudos sabidamente elegíveis, vindos de buscas preliminares ou de revisões prévias, e (b) atingir uma concordância mínima pré-especificada no piloto. Se falhar, o LLM não é usado e entra o mecanismo S6 como alternativa. | ● | ◐ | ◐ | AHRQ 2026 (resultados envelhecem rápido; desempenho varia entre contextos); Dennstädt 2024 (sensibilidade ao prompt). A lógica do *seed set* vem da validação de buscas por recall relativo. | **PE** (diferencial central) |
| **S6** | **Reavaliação intra-avaliador mascarada** de uma amostra aleatória, depois de um intervalo e em ordem embaralhada, para estimar a deriva da aplicação dos critérios ao longo do tempo. | ◐ | ○ | ◐ | Evidência direta escassa; a mesma pessoa compartilha os próprios vieses (Memorial, seção 8.3). | **PE** |
| **S7** | **Exclusão no texto completo exige citação literal** da passagem que justifica o motivo, tanto do humano quanto do LLM. Afirmação do LLM sem citação verificável não é aceita. | ● | ◐ | ◐ | Fontelo 2026: o LLM **fabricou** uma inconsistência, e a linguagem de confiança não distinguiu fabricação de acerto. MECIR C41 (documentar motivos de exclusão). | **AS** |
| **S8** | **Busca de citações** (para trás e para frente) dos estudos incluídos, como rede de segurança contra falsas exclusões. | ● | ○ | ○ | Affengruber 2022: a checagem de listas de referências recuperou todas as falsas exclusões (8%) em um estudo; a evidência é limitada. | **AS** (fraca) |
| **S9** | **Registro integral**: modelo e versão datada, parâmetros, prompt, saída bruta, divergências e resolução. | — | — | — | RAISE/declaração conjunta 2025; ISPOR 2026; AHRQ 2026 (relato inconsistente no campo). Não reduz erros por si, mas torna o processo auditável. | **RE** |

### 3.2 Riscos residuais (a declarar no manual e nos artigos)

| Risco | Origem | Mitigação parcial |
|---|---|---|
| Erros compartilhados entre humano e LLM, como resumos pouco informativos ou estudos fora do inglês | Affengruber 2022: até 8% das falsas exclusões vêm de títulos ou resumos pouco informativos; 11% dos estudos em outros idiomas foram falsamente excluídos | S3 (na dúvida, inclui), S8 |
| Viés de proeminência do LLM, que perde estudos menores, mais antigos ou de escopo mais estreito | Fontelo 2026 | S8; análise de sensibilidade por características dos estudos |
| **A F2 é substituída só em parte**: o LLM é um aplicador diferente, mas não um par com julgamento clínico | Natureza do mecanismo | Relatar como limitação; documentar justificativas (S7) |
| Deriva de versão do modelo | AHRQ 2026 | S5 (qualificação por revisão); S9 |
| Contaminação: o LLM pode ter visto a revisão no treinamento | Memorial, seção 10.3 | Na avaliação, usar revisões publicadas depois da data de corte do modelo |

---

## 4. Módulos de extração e risco de viés (esboço; detalhamento posterior)

| Etapa | Mecanismos candidatos | Evidência-chave (provisória) | Risco residual central |
|---|---|---|---|
| **Dados de desfecho (C46)** | Extração humana + extração independente por LLM + comparação automática campo a campo + resolução na fonte. **Todo dado numérico é conferido na fonte original.** Checagens computacionais de plausibilidade (soma dos braços, eventos menores ou iguais ao N, erro-padrão versus desvio-padrão). | Gartlehner 2025 (*Ann Intern Med*): LLM verificado por humano teve acurácia de 91,0%, contra 89,0% só com humanos. Andersen 2025 (*CESM*): F1 de cerca de 90%, com 4% de confabulações. Kataoka 2026 (*RSM*): pior em dados numéricos. AHRQ 2026: acurácia mediana de 54% na extração de resultados. | Erros numéricos que afetam a estimativa combinada |
| **Características dos estudos (C45)** | Mesmo fluxo, com conferência amostral | Andersen 2025: melhor desempenho em variáveis padronizadas | Pequeno |
| **Risco de viés (C53)** | Julgamento humano com citação literal (C54 e C55). O LLM só **sinaliza** domínios com possível discordância, sempre com citação, e o humano reavalia o domínio sinalizado. | Nyrhi 2026 (kappa de 0,06 a 0,13 no RoB 2); Kuitunen 2025 (kappa de 0,43); *BMC MRM* 2026 (colaboração humano-IA melhora o desempenho); ISPOR 2026 (menor maturidade) | **A distância provavelmente continua grande**; relatar com honestidade |

---

## 5. Como medir a "distância" (operacionalização do D-015)

**Desenho pareado eficiente:** numa só passagem de trabalho humano obtêm-se dois braços.
- **Braço H (humano sozinho):** as decisões ou extrações do humano **antes** da reconciliação com o LLM.
- **Braço H+S (SURE-QC):** as decisões ou extrações **depois** da aplicação dos mecanismos.
- **Referência (R):** as decisões ou dados finais da equipe em dupla da revisão original.

| Módulo | Benefício (H+S contra H) | Distância (H+S contra R) |
|---|---|---|
| Seleção | Diferença na sensibilidade (estudos recuperados) e na carga de trabalho | % de estudos incluídos por R que H+S perdeu; impacto desses estudos na estimativa combinada |
| Dados de desfecho | Redução de erros por item, por tipo e por gravidade | % de itens divergentes de R depois da adjudicação na fonte; **diferença na estimativa combinada e no IC da meta-análise refeita**; mudança de conclusão (sim ou não) |
| Risco de viés | Concordância com R por domínio, antes e depois da sinalização | Kappa e discordâncias por domínio em relação a R |

Cuidados: (1) R também contém erros. Divergências entre H+S e R devem ser adjudicadas na fonte, sem que se presuma que R esteja sempre certo, e a adjudicação precisa ser registrada e mascarada quanto ao braço sempre que possível. (2) O resultado estima o desempenho do framework **aplicado por um avaliador** (Memorial, seção 10.6).

---

## 6. Decisão pendente: qual módulo validar primeiro (revisão do D-010)

O mapa de criticidade (seção 1.1) mostra que **a triagem de títulos e resumos já é aceita com revisor único pela Cochrane**. Uma validação só dessa etapa atacaria a distância normativa menos importante, e um parecerista provavelmente apontaria isso.

| Opção | Relevância normativa | Dados de referência | Viabilidade (até 31/01, sozinho) |
|---|---|---|---|
| A. Triagem de títulos e resumos (D-010 atual) | Baixa (já aceitável) | SYNERGY (pronto) | Alta |
| B. Seleção completa (triagem + texto completo, C39) | Alta | SYNERGY (rótulos finais); exige PDFs dos candidatos, nem todos de acesso aberto | Média ou baixa (viés de disponibilidade dos textos) |
| **C. Extração de dados de desfecho (C46)** | **Alta**; afeta diretamente a meta-análise | Dados publicados de revisões Cochrane (extraídos em dupla) + ensaios de acesso aberto (PMC) | **Média ou alta** (cerca de 30 a 50 ensaios) |

**Recomendação do assistente:** opção C como primeiro módulo validado. Motivos: (1) ataca uma exigência obrigatória; (2) permite medir a distância no que mais importa, a estimativa combinada da meta-análise; (3) há evidência-base forte para fundamentar o protocolo (Gartlehner 2025, Andersen 2025); (4) não depende de bases de assinatura. O módulo de seleção continua no manual, fundamentado pela seção 3, com validação numa etapa posterior.
