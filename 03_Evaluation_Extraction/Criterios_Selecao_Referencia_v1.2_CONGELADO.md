# SURE-QC — Avaliação do módulo de extração: critérios de seleção do conjunto de referência

**Versão:** 1.2 — CONGELADA · **Aprovada pelo pesquisador em:** 2026-12-11 (BRT), sem alterações no rascunho (D-055) · **Substitui:** v1.1 CONGELADA (o arquivo da v1.1 continua guardado, sem alteração)
**Mudanças da v1.2 em relação à v1.1** (avaliação crítica D-052; só os dois impedimentos reais, sem outras mudanças):
1. **Unicidade de revisões e de ensaios** (item 1.1 do D-052): cada revisão entra uma vez; ensaios já extraídos pelo pesquisador não voltam a ser extraídos; checagem de familiaridade antes de cada revisão.
2. **E4 exige que o texto gratuito contenha o dado usado em R** (item 1.2 do D-052).
3. As duas regras valem também para as revisões já selecionadas, antes de qualquer extração.
**Semente:** continua **2679412317**, derivada da v1.0 (D-027). O hash desta versão **não** é usado como semente.
**Vinculado a:** D-017, D-019, D-021 a D-027, D-030, D-031, D-034 a D-053
**Qualquer mudança depois do congelamento** exige nova versão, com justificativa e data registradas no log.

> ⚠️ **Mascaramento:** este documento não contém, nem conterá, dados numéricos das revisões. A lista das revisões selecionadas e o conjunto de referência ficam em arquivo separado, guardado pelo assistente.

---

## 1. Unidade de seleção

- **Revisão:** revisão Cochrane de intervenção (Cochrane Database of Systematic Reviews).
- **Meta-análise-alvo:** dentro de cada revisão, 1 ou 2 meta-análises de desfechos críticos.
- **Unidade de extração:** o par ensaio × desfecho, com os itens numéricos necessários à meta-análise.

## 2. Critérios de elegibilidade das revisões

| Nº | Critério | Justificativa |
|---|---|---|
| E1 | Revisão Cochrane de intervenção, nova ou atualizada. **Janela principal (pós-corte):** publicada depois da data de corte do modelo GPT-6.1 Sol (`gpt-6.1-sol`), 2026-04-30; operacionalização: [dp] a partir de 2026-05-01. **Ampliação 1 (acionada e executada, D-035 e D-036):** [dp] de 2025-01-01 a 2026-04-30. **Ampliações seguintes (D-047):** se a ordem vigente se esgotar antes de o tamanho da seção 4 ser atingido, a janela recua um ano civil de cada vez (2024, depois 2023 e assim por diante). Cada ampliação usa a mesma estratégia de busca, ordena os PMIDs, embaralha com a mesma semente e anexa a nova ordem ao fim da anterior, e é registrada antes de qualquer candidata nova ser examinada. **Revisões pós-corte publicadas depois da busca original (D-047):** a cada 30 dias, a busca da janela principal é repetida só para as publicações novas; as candidatas novas são embaralhadas com a mesma semente e examinadas **antes** de continuar a ordem pré-corte em curso, porque não podem estar no treinamento do modelo. | Reduz o risco de o LLM ter memorizado os dados processados pela revisão. **Limitações:** (1) os artigos dos ensaios são anteriores e podem estar no treinamento do modelo, qualquer que seja a data da revisão; (2) as revisões das ampliações são anteriores ao corte. Análise pré-especificada: resultados relatados separadamente antes e depois do corte (D-035). |
| E2 | Contém pelo menos uma meta-análise com **3 ou mais ensaios randomizados de grupos paralelos** num desfecho que consta da tabela *Summary of findings* | É o desfecho que pesa nas conclusões (MECIR C46, C52). |
| E3 | Desfecho **dicotômico** (eventos/N) ou **contínuo** (média, DP, N, ou equivalentes) | São os tipos de dado mais frequentes em meta-análises de intervenção e têm perfis de erro diferentes. **Escopo da validação, não do manual:** outros tipos (tempo até o evento, estimativas ajustadas com IC, contagens e taxas, ordinais) são cobertos pelo manual com maturidade PE e ficam para os ciclos seguintes (D-022). |
| E4 | Pelo menos 3 dos ensaios da meta-análise-alvo têm **texto completo gratuito que contém os dados do desfecho-alvo usados pela revisão**. **Operacionalização (D-034, D-053):** (a) o texto conta se estiver no PMC ou se o OpenAlex der `oa_status` gold, diamond, hybrid ou bronze; "green" isolado (por exemplo, preprint ou repositório) **não** conta; (b) o assistente confere, ao montar R e sem exibir números, que o texto gratuito traz o dado do desfecho-alvo usado na meta-análise; (c) ensaios cujo dado em R veio de fonte indisponível (dados não publicados, contato com autores, relatório fechado) saem da meta-análise-alvo, e o E4 é recontado sem eles. | Viabilidade sem acesso institucional. O pesquisador e o LLM usam exatamente a mesma fonte, e essa fonte contém o dado de R. Sem (b) e (c), uma divergência causada pela fonte seria contada como erro de extração. |
| E5 | O texto completo da revisão, **com os gráficos de floresta da meta-análise-alvo**, está acessível ao assistente. **Operacionalização (D-038):** revisões cujas análises estão só no material suplementar, fora do PDF, não cumprem o E5 (o site da Cochrane Library recusa acesso automatizado). | Necessário para montar R. |

**Meta-análise-alvo (D-031):** seguir a ordem dos desfechos da tabela *Summary of findings*; exigir 3 ou mais ECR de grupos paralelos, desfecho dicotômico ou contínuo e 3 ou mais ensaios gratuitos; no máximo 2 meta-análises por revisão, uma de cada tipo; usar o total geral da meta-análise (não subgrupos); nos ensaios com vários braços, seguir o par de braços usado pela revisão.

**Exclusões:** revisões de acurácia diagnóstica, de rede (NMA), com dados individuais (IPD), metodológicas e overviews. Na meta-análise-alvo, ficam de fora ensaios cluster e crossover, que exigem extração especial. **Limitação declarada para o 1º ciclo.** Também ficam de fora temas que o pesquisador já tenha estudado, para evitar memória prévia dos dados (D-023):
- **Transtorno do espectro autista (TEA):** qualquer revisão cuja população-alvo inclua pessoas com TEA, cujas intervenções sejam dirigidas ao TEA, ou que trate de transtornos do neurodesenvolvimento incluindo participantes com TEA.
- **Orbitopatia de Graves.**

**Unicidade de revisões e de ensaios (D-053):**
- **Revisões:** cada revisão Cochrane (número CD) entra uma única vez. Vale a primeira versão que aparecer na ordem sorteada; as demais versões são excluídas por duplicidade. As versões da revisão de desenvolvimento também ficam de fora.
- **Ensaios:** um ensaio já extraído pelo pesquisador (revisão de desenvolvimento, piloto contínuo ou revisão de avaliação anterior) é retirado da meta-análise-alvo das revisões seguintes **antes** de aplicar o E4. O ensaio é identificado pelo nome do estudo na revisão, cruzado com o DOI ou o PMID da publicação e com o registro do ensaio, quando houver.
- **Justificativa:** uma segunda extração do mesmo ensaio não é independente (memória do pesquisador) e duplicaria pares.

**Checagem de familiaridade (D-023, D-053):** **antes da extração de cada revisão**, o pesquisador recebe só os títulos dos ensaios dela, sem nenhum número, e marca qualquer ensaio que já tenha lido. Ensaios marcados são substituídos, seguindo a ordem aleatória, ou excluídos, com registro.

## 3. Procedimento de seleção (executado pelo assistente)

1. Busca no PubMed: `"Cochrane Database Syst Rev"[Journal]`, com as janelas do E1. A estratégia exata, a data e a lista de PMIDs (com hash) ficam registradas.
2. Os candidatos são embaralhados com a **semente 2679412317** (`random.Random(semente).shuffle()`, Python 3, sobre a lista de PMIDs ordenada numericamente) e avaliados nessa ordem contra E1 a E5.
3. **Etapa 1:** duplicidade de revisão (regra de unicidade), acesso aberto da revisão e tipo de publicação (protocolos e revisões que não são de intervenção ficam de fora).
4. **Pré-filtro (D-041, D-042):** só condições necessárias de E2, E4 e E5, pelo resumo e pelo XML aberto. **Toda exclusão automática é conferida manualmente** antes de valer; na dúvida, o PDF é pedido. Falha de acesso nunca vira exclusão.
5. **Transferência mascarada (D-030):** o pesquisador recebe só links diretos para o PDF, em ordem de código CD, e envia os arquivos sem abri-los.
6. Os elegíveis são incluídos até atingir o tamanho da seção 4.
7. **Conjunto de desenvolvimento:** a primeira revisão elegível (já definida) vai para o piloto e **não entra** na avaliação.
8. **Conjunto de avaliação:** as revisões elegíveis seguintes.
9. Tudo fica registrado: revisões avaliadas, motivos de exclusão e revisões incluídas. O registro fica privado até o fim da Camada 2.

## 4. Tamanho amostral (estudo confirmatório)

- **Hipótese principal (D-015, D-043):** a condução individual com SURE-QC (camada H2) tem menos pares com erro do que a condução individual sem controles (camada H0). Um par tem erro quando pelo menos um número difere da referência R depois da adjudicação na fonte.
- **Teste principal:** McNemar para dados pareados, ajustado pelo agrupamento dos pares dentro das revisões (Obuchowski 1998, Stat Med; doi:10.1002/(SICI)1097-0258(19980715)17:13<1495::AID-SIM863>3.0.CO;2-I). Bicaudal, alfa de 0,05, poder de 80%.
- **Menor melhora relevante (decisão do pesquisador, D-047):** **redução relativa líquida de 20%** dos pares com erro (p10 − p01 = 0,20 × p0). Âncora: a extração dupla teve cerca de 18% menos erros que a única (Buscemi 2006, doi:10.1016/j.jclinepi.2005.11.010).
- **Piloto interno cego (D-046, D-047):** o tamanho final **não é suposto: é estimado com os dados**.
  1. **Tamanho de planejamento**, usado só para decidir quando reestimar: cenário com p0 = 0,25, CCI = 0,05 e 4,5 pares por revisão, o que dá cerca de 268 pares (228 × 1,175).
  2. **Momento da reestimação:** quando o conjunto de avaliação tiver **pelo menos metade do tamanho de planejamento (134 pares) e pelo menos 10 revisões**, o que ocorrer por último.
  3. **O que é estimado:** só os parâmetros de incômodo, ou seja, a proporção de pares com erro em H0 (p0), a proporção de pares discordantes entre H0 e H2 (ψ) e a CCI entre revisões. A diferença entre H0 e H2 **não é calculada nem mostrada** nesse momento.
  4. **Tamanho final:** McNemar exato com ψ estimado e δ = 0,20 × p0 estimado, multiplicado pelo efeito de desenho estimado. O tamanho final nunca é menor que o número de pares já incluídos.
  5. **Reestimação única,** pré-especificada. Os dados do piloto interno entram na análise final.
- **Sem prazo (D-045):** a seleção e a extração continuam até atingir o tamanho final ou até a regra de ampliação do E1 não encontrar mais candidatas. Neste último caso, o poder alcançado é declarado.
- **Desenvolvimento:** 1 revisão (já definida).
- Cálculos e scripts com hash: `Tamanho_Amostral/` (v0.1 a v0.3).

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

## 7. Aprovação

- v1.0: aprovada pelo pesquisador em 2026-12-11 (D-027).
- v1.1: aprovada pelo pesquisador em 2026-12-11, com as 5 propostas do assistente (D-048).
- **v1.2: aprovada pelo pesquisador em 2026-12-11, sem alterações no rascunho (D-055).**
