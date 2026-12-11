# SURE-QC — Avaliação do módulo de extração: critérios de seleção do conjunto de referência

**Versão:** 0.1 (rascunho para aprovação do pesquisador) · **Data:** 2026-12-10 (BRT)
**Vinculado a:** D-017 (módulo), D-019 (avaliação em camadas), D-021 (divisão de papéis)
**Regra:** estes critérios devem ser aprovados e registrados no log **antes** de o assistente consultar qualquer revisão candidata.

> ⚠️ **Mascaramento:** este documento não contém, nem conterá, dados numéricos das revisões. A lista das revisões selecionadas e o conjunto de referência ficarão em arquivo separado, guardado pelo assistente.

---

## 1. Unidade de seleção

- **Revisão:** revisão Cochrane de intervenção (Cochrane Database of Systematic Reviews).
- **Meta-análise-alvo:** dentro de cada revisão, 1 ou 2 meta-análises de desfechos críticos.
- **Unidade de extração:** o par ensaio × desfecho, com os itens numéricos necessários à meta-análise.

## 2. Critérios de elegibilidade das revisões

| Nº | Critério | Justificativa |
|---|---|---|
| E1 | Revisão Cochrane de intervenção, nova ou atualizada, **publicada de 2025-01-01 em diante** | Reduz o risco de o LLM ter visto a revisão no treinamento (Memorial, seção 10.3). A data de corte será ajustada ao modelo escolhido. |
| E2 | Contém pelo menos uma meta-análise com **3 ou mais ensaios randomizados de grupos paralelos** num desfecho que consta da tabela *Summary of findings* | É o desfecho que pesa nas conclusões (MECIR C46, C52). |
| E3 | Desfecho **dicotômico** (eventos/N) ou **contínuo** (média, DP, N, ou equivalentes) | Cobre os dois tipos de dado mais comuns, com riscos de erro diferentes. |
| E4 | Pelo menos 3 dos ensaios da meta-análise-alvo têm **texto completo gratuito** (PMC ou acesso aberto do editor) | Viabilidade sem acesso institucional. O pesquisador e o LLM usam exatamente a mesma fonte. |
| E5 | O texto completo da revisão está acessível ao assistente | Necessário para montar R. |

**Exclusões:** revisões de acurácia diagnóstica, de rede (NMA), com dados individuais (IPD), metodológicas e overviews. Na meta-análise-alvo, ficam de fora ensaios cluster e crossover, que exigem extração especial. **Limitação declarada para o 1º ciclo.** Também ficam de fora temas que o pesquisador já tenha estudado (por exemplo, a orbitopatia de Graves), para evitar memória prévia dos dados.

## 3. Procedimento de seleção (executado pelo assistente)

1. Busca no PubMed: `"Cochrane Database Syst Rev"[Journal]`, publicação de 2025-01-01 em diante. A estratégia exata e a data ficam registradas.
2. Os candidatos são embaralhados com **semente aleatória registrada** e avaliados nessa ordem contra E1 a E5.
3. Os elegíveis são incluídos até atingir a meta de tamanho (seção 4).
4. **Conjunto de desenvolvimento:** a primeira revisão elegível vai para o piloto (formulário, prompts, scripts) e **não entra** na avaliação.
5. **Conjunto de avaliação:** as revisões elegíveis seguintes.
6. Tudo fica registrado: revisões avaliadas, motivos de exclusão e revisões incluídas. O registro fica privado até o fim da Camada 2.

## 4. Tamanho-alvo

- **Avaliação:** de 3 a 5 revisões, totalizando cerca de **30 a 50 ensaios** (pares ensaio × desfecho), conforme o tempo disponível até 2027-01-31.
- **Desenvolvimento:** 1 revisão, com cerca de 3 a 6 ensaios.
- *Justificativa:* é um estudo de viabilidade e estimativa, não um teste de hipótese com poder calculado (D-015). As estimativas serão apresentadas com IC 95%, considerando o agrupamento de itens dentro de ensaios e de ensaios dentro de revisões.

## 5. Itens a extrair (por ensaio × desfecho)

| Tipo de desfecho | Itens |
|---|---|
| Dicotômico | N randomizado por braço; N analisado por braço; eventos por braço; tempo de seguimento usado |
| Contínuo | N analisado por braço; média por braço (ou mudança desde a linha de base); DP, ou EP/IC/p convertível; escala e direção (maior = melhor ou pior); tempo de seguimento usado |
| Comum | Identificação dos braços (intervenção ou controle); fonte do dado (página, tabela ou figura) |

O pesquisador recebe, para cada revisão, uma **ficha sem números** com a pergunta (PICO), a definição do desfecho, o tempo de seguimento preferido e as regras de prioridade (por exemplo, ITT antes de per-protocol), **conforme os métodos da própria revisão Cochrane**, além da lista de ensaios e do acesso aos textos.

## 6. Referência (R) e meta-análise de comparação

- **R** = os dados por ensaio que a revisão Cochrane usou na meta-análise-alvo.
- Para comparar igual com igual, a **meta-análise de referência é recalculada** só com os ensaios de acesso aberto incluídos na avaliação, com o mesmo modelo e a mesma medida de efeito da revisão. O mesmo é feito com os dados de cada camada (H0, H1, H2).

## 7. Questões para decisão do pesquisador

1. Você aprova os critérios E1 a E5 e as exclusões?
2. Você confirma que **não** estudou nenhum tema específico que deva ser excluído, além da orbitopatia de Graves?
3. A data de corte (E1) depende do modelo da OpenAI a ser usado. Fica pendente até a escolha do modelo.
