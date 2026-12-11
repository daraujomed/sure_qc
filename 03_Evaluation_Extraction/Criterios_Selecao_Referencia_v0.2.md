# SURE-QC — Avaliação do módulo de extração: critérios de seleção do conjunto de referência

**Versão:** 0.2 (rascunho para aprovação do pesquisador) · **Data:** 2026-12-10 (BRT)
**Mudanças em relação à v0.1:** E1 ajustado à data de corte do modelo, com regra de ampliação; E3 com escopo explícito (D-022); exclusão de TEA e checagem de familiaridade (D-023).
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
| E1 | Revisão Cochrane de intervenção, nova ou atualizada, **publicada depois da data de corte de conhecimento do modelo escolhido**. **Regra de ampliação pré-especificada:** se houver menos de 4 revisões elegíveis (3 de avaliação + 1 de desenvolvimento), a janela é ampliada para publicações de 2025-01-01 em diante, e a ampliação é declarada. | Reduz o risco de o LLM ter memorizado os dados já processados pela revisão. **Limitação inevitável:** os artigos dos ensaios são anteriores e podem estar no treinamento do modelo, qualquer que seja a data da revisão. |
| E2 | Contém pelo menos uma meta-análise com **3 ou mais ensaios randomizados de grupos paralelos** num desfecho que consta da tabela *Summary of findings* | É o desfecho que pesa nas conclusões (MECIR C46, C52). |
| E3 | Desfecho **dicotômico** (eventos/N) ou **contínuo** (média, DP, N, ou equivalentes) | São os tipos de dado mais frequentes em meta-análises de intervenção e têm perfis de erro diferentes. **Escopo da validação, não do manual:** outros tipos (tempo até o evento, estimativas ajustadas com IC, contagens e taxas, ordinais) são cobertos pelo manual com maturidade PE e ficam para os ciclos seguintes (D-022). |
| E4 | Pelo menos 3 dos ensaios da meta-análise-alvo têm **texto completo gratuito** (PMC ou acesso aberto do editor) | Viabilidade sem acesso institucional. O pesquisador e o LLM usam exatamente a mesma fonte. |
| E5 | O texto completo da revisão está acessível ao assistente | Necessário para montar R. |

**Exclusões:** revisões de acurácia diagnóstica, de rede (NMA), com dados individuais (IPD), metodológicas e overviews. Na meta-análise-alvo, ficam de fora ensaios cluster e crossover, que exigem extração especial. **Limitação declarada para o 1º ciclo.** Também ficam de fora temas que o pesquisador já tenha estudado, para evitar memória prévia dos dados (D-023):
- **Transtorno do espectro autista (TEA):** qualquer revisão cuja população-alvo inclua pessoas com TEA, cujas intervenções sejam dirigidas ao TEA, ou que trate de transtornos do neurodesenvolvimento incluindo participantes com TEA.
- **Orbitopatia de Graves.**

**Checagem de familiaridade (D-023):** antes de começar a extração, o pesquisador recebe só os títulos dos ensaios selecionados, sem nenhum número, e marca qualquer ensaio que já tenha lido. Ensaios marcados são substituídos, seguindo a ordem aleatória, ou excluídos, com registro.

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
2. ~~Temas a excluir~~ → resolvido no D-023 (TEA e orbitopatia de Graves).
3. **Modelo da OpenAI e data de corte (E1):** pendente (D-024).
