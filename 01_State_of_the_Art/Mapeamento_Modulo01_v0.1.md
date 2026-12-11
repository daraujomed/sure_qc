# SURE-QC — Módulo 01: mapeamento exploratório do estado da arte

**Versão:** 0.1 · **Data:** 2026-12-10 (BRT) · **Status:** exploratório, não sistemático
**Fonte:** PubMed, acessado pelo assistente de IA. Seleção pelo título e resumo; nenhum texto completo foi lido.
**Limitações:** sem Embase, Scopus, arXiv, medRxiv ou literatura cinzenta; uma única pessoa (o assistente) selecionou os registros; as buscas foram amplas, não otimizadas. **Este documento não serve como revisão de escopo publicável.** Ele só orienta decisões de escopo do framework.

---

## 1. Buscas realizadas (PubMed, 2026-12-10)

| # | Busca | Filtro | Total |
|---|---|---|---|
| B1 | `(large language model OR GPT OR ChatGPT) AND (title abstract screening) AND systematic review` | 2023– | 111 |
| B2 | `(large language model OR GPT) AND data extraction AND systematic reviews AND accuracy` | 2023– | 175 |
| B3 | `(large language model OR GPT) AND risk of bias assessment AND randomized trials` | 2023– | 135 |
| B4 | `data extraction errors systematic reviews single versus double extraction` | — | 6 |
| B5 | `generative artificial intelligence evidence synthesis evaluation guidance Research Synthesis Methods` | 2024– | 16 |
| B6 | `single reviewer AND (large language model OR artificial intelligence) AND systematic review` | 2023– | 707 |
| Complementares | Gartlehner/Waffenschmidt/Affengruber; RAISE; DOIs do memorial | — | — |

Em cada busca, só os primeiros 10 a 25 resultados por relevância foram examinados. **Muitos resultados eram revisões clínicas *sobre* IA, e não estudos de IA *aplicada a* revisões.** Esse ruído foi descartado. Para a fase sistemática, as buscas precisam de termos mais específicos.

---

## 2. Estudos relevantes identificados

### 2.1 Diretrizes, posicionamentos e frameworks

| Referência | Achado-chave para o SURE-QC |
|---|---|
| Declaração conjunta Cochrane/Campbell/JBI/CEE, 2025 — doi:10.1002/cl2.70074 | Apoia o RAISE; o autor da síntese é o responsável final pelo uso de IA. |
| Gartlehner et al., 2025, *Cochrane Evid Synth Methods* — doi:10.1002/cesm.70063 | Posicionamento do Rapid Reviews Methods Group sobre IA em revisões rápidas. Texto completo a ler. |
| **Fleurence et al., 2026, *Value Health*** (ISPOR Task Force) — doi:10.1016/j.jval.2026.08.007 | Avaliação de 115 estudos (até jul/2025). As evidências **apoiam** IA generativa na triagem de alta sensibilidade e na extração de primeira passagem, **sempre com humano no circuito**. Uso autônomo não é apoiado. **O risco de viés tem a menor maturidade.** Recomenda regras pré-especificadas para sinalizar registros e resolver conflitos. |
| **Sousa-Pinto et al., 2026, *J Clin Epidemiol*** — doi:10.1016/j.jclinepi.2026.112411 | O GRADE Working Group desenvolve o GRADErater, uma ferramenta oficial de automação da certeza da evidência baseada em regras decisórias, com supervisão humana. |
| **Shen et al., 2025, *BMJ Digit Health AI*** — doi:10.1136/bmjdhai-2025-000017 | **Framework conceitual concorrente:** integra LLMs às seis etapas de uma revisão sistemática com meta-análise, como "consultores" ou "assistentes". **Não foi validado empiricamente** e **não aborda o revisor único.** |
| Teperikidis et al., 2024, *Minerva Cardiol Angiol* — doi:10.23736/S2724-5683.24.06568-2 | Tutorial de uso do ChatGPT em todas as etapas. Não é validação. |
| Fabiano et al., 2024, *JCPP Adv* — doi:10.1002/jcv2.12234 | Guia prático de ferramentas de IA para revisões. Não é validação. |

### 2.2 Revisor único (sem IA): evidências de base

| Referência | Achado-chave |
|---|---|
| Waffenschmidt et al., 2019 — doi:10.1186/s12874-019-0782-0 | Mediana de 5% de estudos perdidos (3% entre experientes, 13% entre menos experientes). Em 3 de 7 triagens, todas do mesmo revisor pouco experiente, as conclusões da meta-análise mudariam. |
| Gartlehner et al., 2020 — doi:10.1016/j.jclinepi.2020.01.005 | Revisor único: sensibilidade de 86,6%. Dupla: 97,5%. |
| Affengruber et al., 2022, *Syst Rev* — doi:10.1186/s13643-022-02109-w | Métodos para recuperar falsas exclusões. A checagem de listas de referências recuperou todas as falsas exclusões (8%) em um estudo. A evidência é escassa. |

### 2.3 IA aplicada à triagem por revisor único (o concorrente direto)

| Referência | Achado-chave |
|---|---|
| **Affengruber, Kleijnen & Gartlehner, 2026, *Syst Rev*** (protocolo) — doi:10.1186/s13643-025-03031-7 | Avalia ASReview, DAISY, EPPI-Reviewer e Rayyan como verificadores secundários na triagem por revisor único. Referência: dupla humana. Registro no OSF: osf.io/dky26. **Não inclui LLMs generativos nem etapas além da triagem.** Resultados ainda não localizados. |

### 2.4 LLMs na triagem (título e resumo): referência é a dupla humana ou o consenso

| Referência | Modelos | Achado-chave |
|---|---|---|
| Matsui et al., 2024, *JMIR* — doi:10.2196/52758 | GPT-3.5 e GPT-4 | Estratégia em 3 camadas. Sensibilidade do GPT-4 entre 0,81 e 0,88, comparável à humana (0,78 a 1,00). Todos os estudos da meta-análise foram incluídos. |
| Oami et al., 2025, *JMIR Med Inform* — doi:10.2196/64682 | GPT-3.5 e GPT-4 Turbo | GPT-4T: sensibilidade 0,85 e especificidade 0,98. |
| Oami et al., 2024, *JAMA Netw Open* — doi:10.1001/jamanetworkopen.2024.20496 | GPT-4 | Triagem nas diretrizes japonesas de sepse. Detalhes a ler. |
| **Dogra et al., 2025, *Acad Radiol*** — doi:10.1016/j.acra.2025.08.014 | GPT-4o, Gemini e Llama | Sensibilidade variável (F1 de 0,39 a 0,85). **Viés de autoridade:** quando a divergência era apresentada como "LLM versus humano", os modelos tendiam a adotar o rótulo humano. **Implicação direta: a IA não deve ver a decisão humana.** |
| Dennstädt et al., 2024, *Syst Rev* — doi:10.1186/s13643-024-02575-4 | LLMs abertos | Pequenas mudanças no prompt ou na escala Likert alteraram muito o desempenho. **Implicação: congelar o prompt antes do teste.** |
| Guo et al., 2024, *JMIR* — doi:10.2196/48996 | GPT | Sensibilidade para incluídos de 0,76. Kappa entre humanos de 0,46. |
| Vivekanantha et al., 2025, *Curr Rev Musculoskelet Med* — doi:10.1007/s12178-025-10001-y | GPT-5 via API da OpenAI | Precedente de uso da API com scripts em Python e referência humana dupla. |
| Liu et al., 2026, *J Healthc Inform Res* — doi:10.1007/s41666-026-00246-8 | LLMs em duas etapas | Modelo barato na primeira passagem e reavaliação seletiva. Útil para o custo. |
| REFLECTIVE-TIAB, 2026, *Expert Rev Pharmacoecon* — doi:10.1080/14737167.2026.2691995 | 9 LLMs | Otimização automática de prompt com perda que penaliza falsos negativos. |
| Insuk et al., 2025, *J Med Syst* — doi:10.1007/s10916-025-02246-4 | ChatGPT-4o e Claude 3.5 | Comparação com revisores juniores em obstetrícia. |
| Li et al., 2025, *JAMIA* — doi:10.1093/jamia/ocaf030 | GPT-4 | Triagem com sensibilidade de 90% e kappa de 0,71; extração com F1 de 93. Sistema com humano no circuito. |
| *J Clin Epidemiol*, 2026 (RS de LLMs em revisões) — doi:10.1016/j.jclinepi.2026.112221 | vários | Desempenho "promissor em algumas tarefas", com cautela na implementação. **Texto completo prioritário.** |
| Scherbakov et al., 2025, *JAMIA* — doi:10.1093/jamia/ocaf063 | vários (172 estudos) | Só 15% eram revisões reais que declararam uso de LLM. A extração foi a etapa mais automatizada. |

### 2.5 LLMs na extração de dados

| Referência | Achado-chave |
|---|---|
| **Gartlehner et al., 2025, *Ann Intern Med*** (estudo dentro de revisões, prospectivo) — doi:10.7326/ANNALS-25-00739 | **O estudo mais importante para o SURE-QC.** Comparou a **extração por LLM (Claude) verificada por um humano** com a **extração só por humanos**, em 6 revisões reais e 9.341 dados. Acurácia: 91,0% com IA contra 89,0% só com humanos. Erros maiores: 2,5% contra 2,7%. A IA economizou 41 minutos por estudo. **⚠️ Falta confirmar no texto completo se o braço só humano tinha extração única com verificação ou extração dupla. Isso define o quanto o resultado vale para o revisor único.** |
| **Kataoka et al., 2026, *Res Synth Methods*** — doi:10.1017/rsm.2025.10030 | GPT-4o e o3 em extração **autônoma**: acurácia de 75% no conjunto atualizado. Melhor em variáveis de texto do que em **numéricas**. **"Ainda não substitui humanos para dados numéricos."** Implicação: a IA verifica, mas os dados numéricos são sempre conferidos na fonte. |

### 2.6 LLMs na avaliação de risco de viés

| Referência | Achado-chave |
|---|---|
| **Nyrhi et al., 2026, *EBioMedicine*** (pré-registrado) — doi:10.1016/j.ebiom.2026.106238 | ChatGPT o3, DeepSeek, Gemini e Grok em 200 ensaios. **RoB 1: kappa de 0,27 a 0,39. RoB 2: kappa de 0,06 a 0,13.** Os modelos sinalizam problemas em excesso. Nenhum é confiável sozinho; sugere-se uso como triagem ou segundo avaliador supervisionado. |
| Kuitunen et al., 2025, *Neonatology* — doi:10.1159/000544857 | GPT-4o com RoB 1: kappa geral de 0,43. "Não deve ser promovido." |
| Lai et al., 2024, *JAMA Netw Open* — doi:10.1001/jamanetworkopen.2024.12687 | Dois LLMs com taxa de acerto de 84% a 90%, mas F1 abaixo de 0,50 em alguns domínios. Resultados mais otimistas, com desenho diferente. |

### 2.7 Precedentes de revisão com revisor único

| Referência | Observação |
|---|---|
| Shamsi et al., 2025, *J Multidiscip Healthc* — doi:10.2147/JMDH.S545110 | 2.504 revisões com autor único (2000–2023). Conclusão **crítica** a essa prática. |
| Li et al., 2026, *JMIR Med Inform* — doi:10.2196/79039 | Revisão publicada com triagem feita por "one computer science researcher under supervision". É um precedente editorial isolado. |
| Phillipson et al., 2025, *BMJ Lead* — doi:10.1136/leader-2025-001269 | Extração feita por um único revisor, depois de piloto em dupla. Prática aceita em alguns periódicos. |

---

## 3. Matriz de lacunas (versão preliminar)

Legenda: ●●● evidência razoável · ●● alguma evidência · ● escassa · ○ não localizada neste mapeamento

| Etapa | IA ou ML clássico com equipe dupla | LLM com equipe dupla ou referência | **Revisor único + ML clássico** | **Revisor único + LLM** | Impacto na meta-análise |
|---|---|---|---|---|---|
| Triagem de título e resumo | ●●● | ●●● | ●● (Affengruber, protocolo) | **○** | ● (Waffenschmidt, sem IA) |
| Elegibilidade no texto completo | ● | ● | ○ | **○** | ○ |
| Extração de dados | ●● | ●● (Gartlehner 2025; Kataoka 2026) | ○ | **●? (Gartlehner 2025, se o braço for de humano único)** | ○ |
| Risco de viés | ● | ●● (desempenho ruim) | ○ | **○** | ○ |
| GRADE | ● (GRADErater em desenvolvimento) | ● | ○ | **○** | — |
| Fluxo completo integrado e validado | ○ | ● (Shen 2025, só conceitual) | ○ | **○** | ○ |

### Leitura da matriz

1. **Lacuna principal confirmada (provisoriamente):** este mapeamento não encontrou nenhum estudo que avalie **um único revisor humano + LLM como verificador independente**, mascarado para as decisões humanas e com referência externa, em nenhuma etapa. Também não encontrou estudo que meça o **impacto desses erros na meta-análise final**.
2. **Triagem:** é o melhor ponto de partida. Há referências (SYNERGY), um comparador com ML clássico (Affengruber) e muitos estudos de LLM com equipe dupla, cujas métricas servem de comparação.
3. **Extração:** o estudo de Gartlehner (2025) é o mais próximo. Se o braço só humano tiver usado extração dupla, o desenho "LLM + 1 humano ≈ humanos" já sustenta o conceito do SURE-QC para a extração. O texto completo precisa ser lido.
4. **Risco de viés:** a evidência atual é desfavorável ao LLM como avaliador autônomo (kappa de 0,06 a 0,43). No SURE-QC, a IA nesse módulo deve, no máximo, **sinalizar** pontos para reavaliação humana. Esse módulo deve ir por último.
5. **Frameworks concorrentes:** Shen (2025) e o tutorial de Teperikidis são conceituais e não miram o revisor único. A diretriz ISPOR (2026) é geral. **O diferencial defensável do SURE-QC: restrição de revisor único + validação empírica + regras de seguir ou parar.**

---

## 4. Implicações de desenho já sustentadas pela literatura (candidatas ao manual)

| Nº | Regra candidata | Base |
|---|---|---|
| R1 | O LLM nunca recebe a decisão humana; a comparação é feita depois. | Dogra 2025 (viés de autoridade) |
| R2 | O prompt, o modelo e os parâmetros ficam congelados antes do conjunto de teste. | Dennstädt 2024 (sensibilidade ao prompt) |
| R3 | Configurar o LLM para alta sensibilidade. A dúvida inclui. | ISPOR 2026; Memorial, seção 8.2 |
| R4 | Dados numéricos extraídos ou verificados por IA são sempre conferidos na fonte original. | Kataoka 2026 |
| R5 | No risco de viés, o LLM só sinaliza; não julga. | Nyrhi 2026; Kuitunen 2025; ISPOR 2026 |
| R6 | Registrar o modelo com versão datada, os parâmetros, o prompt e a saída bruta. | ISPOR 2026; RAISE |
| R7 | Checagem de listas de referências como rede de segurança contra falsas exclusões. | Affengruber 2022 |

---

## 5. Leitura obrigatória de textos completos (prioridade)

1. Gartlehner et al., 2025, *Ann Intern Med*: composição do braço só humano e protocolo de verificação.
2. Affengruber et al., 2026, *Syst Rev*: desenho, métricas e banco de decisões de revisor único. Verificar se já há resultados publicados (OSF dky26).
3. Fleurence et al., 2026, *Value Health* (ISPOR): quadro de 8 domínios por tarefa.
4. *J Clin Epidemiol*, 2026 (doi:10.1016/j.jclinepi.2026.112221): revisão sistemática de LLMs em revisões sistemáticas.
5. Nyrhi et al., 2026, *EBioMedicine*: desenho pré-registrado, um bom modelo de estudo de validação.
6. Gartlehner et al., 2025, *CESM*, e a declaração conjunta de 2025 (RAISE).
7. Diretrizes da *Research Synthesis Methods* para estudos que avaliam IA generativa (ainda não localizadas).

## 6. Próximos passos do Módulo 01

- [ ] Pesquisador: repetir as buscas B1, B2, B3 e B6 com termos refinados no Embase ou Scopus e no Google Scholar, e registrar a data.
- [ ] Verificar o nome "SURE-QC" no Google Scholar, no OSF e em buscas gerais.
- [ ] Ler os textos completos da seção 5 e atualizar a matriz (v0.2).
- [ ] Verificar o SYNERGY: versão, licença, rótulos (título e resumo ou texto completo) e datas de publicação das revisões, por causa do risco de contaminação.
- [ ] Redigir a definição operacional do problema e o escopo do framework (entregável do Módulo 01).
