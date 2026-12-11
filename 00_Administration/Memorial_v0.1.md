# SURE-QC Framework

## Memorial de discussões, decisões e planejamento metodológico

**Projeto:** desenvolvimento e avaliação de um framework metodológico para revisões sistemáticas conduzidas por um único revisor humano, com mecanismos ampliados de controle de qualidade  
**Idealizador:** Pedro Lucas — graduando em Medicina, 6º período  
**Versão do memorial:** 0.1 — documento de trabalho  
**Data de consolidação:** 10 de dezembro de 2026  
**Status:** desenvolvimento conceitual; framework não validado, não registrado e não publicado como método científico.

> **Natureza deste documento:** memorial consolidado das discussões realizadas com o assistente de IA, incluindo propostas iniciais, contrapontos, reformulações e decisões ainda pendentes. Não constitui transcrição literal da conversa, protocolo final de pesquisa, revisão da literatura concluída ou evidência de validação. As sugestões aqui reunidas devem ser criticamente avaliadas pelo pesquisador antes de serem adotadas. As referências e informações sobre plataformas foram recuperadas da discussão anterior e não foram novamente verificadas nesta consolidação.

---

## Sumário

1. [Contexto, motivação e restrições](#1-contexto-motivação-e-restrições)
2. [Problema metodológico e referenciais](#2-problema-metodológico-e-referenciais)
3. [Alternativas discutidas](#3-alternativas-discutidas)
4. [Evolução da proposta e decisões](#4-evolução-da-proposta-e-decisões)
5. [Identidade científica do SURE-QC](#5-identidade-científica-do-sure-qc)
6. [Arquitetura conceitual do framework](#6-arquitetura-conceitual-do-framework)
7. [Plano diretor do manual operacional](#7-plano-diretor-do-manual-operacional)
8. [Procedimentos preliminares por etapa](#8-procedimentos-preliminares-por-etapa)
9. [Matriz preliminar de contingências](#9-matriz-preliminar-de-contingências)
10. [Desenvolvimento, teste e avaliação empírica](#10-desenvolvimento-teste-e-avaliação-empírica)
11. [Critérios de progressão e consequências de falhas](#11-critérios-de-progressão-e-consequências-de-falhas)
12. [Registro, versionamento e infraestrutura de ciência aberta](#12-registro-versionamento-e-infraestrutura-de-ciência-aberta)
13. [Modelo de repositório científico](#13-modelo-de-repositório-científico)
14. [Autoria, transparência e relato](#14-autoria-transparência-e-relato)
15. [Estratégia de publicação e congresso](#15-estratégia-de-publicação-e-congresso)
16. [Roadmap e marcos decisórios](#16-roadmap-e-marcos-decisórios)
17. [Registro de decisões e questões pendentes](#17-registro-de-decisões-e-questões-pendentes)
18. [Referências e recursos para investigação](#18-referências-e-recursos-para-investigação)
19. [Próxima etapa](#19-próxima-etapa)

---

## 1. Contexto, motivação e restrições

### 1.1. Contexto acadêmico

O projeto surgiu da intenção de fortalecer a formação científica e o currículo durante a graduação em Medicina por meio de revisões sistemáticas, com ou sem meta-análise, apresentações em congressos de especialidade e publicação de artigos completos em periódicos científicos relevantes.

O pesquisador possui experiência anterior com estudos ecológicos, séries temporais, análises epidemiológicas, RStudio e redação científica. Apesar dessa experiência, manifesta interesse em diversificar os delineamentos utilizados e desenvolver competências em síntese de evidências e epidemiologia clínica. Uma experiência anterior com revisão sobre agentes biológicos na orbitopatia de Graves, com 1.044 registros identificados e apenas um estudo na síntese final, foi mencionada como exemplo da importância de avaliar previamente a viabilidade de uma pergunta.

### 1.2. Restrição de recursos humanos

A limitação central não é a inexistência de interesse ou competência científica, mas a indisponibilidade de colaboradores para executar etapas metodológicas que normalmente demandam revisores independentes. O pesquisador não dispõe de grupo de pesquisa e informou expressamente que não há possibilidade de formar ou ingressar em um grupo para suprir essa necessidade.

As sugestões iniciais de procurar colaboradores externos, recorrer ao networking acadêmico ou redistribuir as atividades entre professores foram discutidas, mas deixaram de ser consideradas soluções viáveis para o planejamento atual.

| Atividade | Responsável previsto |
|---|---|
| Concepção, PICO, planejamento e protocolo | Pesquisador principal |
| Estratégias de busca e recuperação de referências | Pesquisador principal |
| Deduplicação, triagem e elegibilidade | Pesquisador principal |
| Extração, verificação e risco de viés | Pesquisador principal |
| Síntese e interpretação | Pesquisador principal, com suporte estatístico quando disponível |
| Meta-análise e conferência estatística | Pesquisador principal e professor de metodologia científica, conforme participação efetiva |
| Redação, submissão e resposta aos revisores | Pesquisador principal |
| Correção ortográfica | Coordenadora de iniciação científica |

Os professores já informaram que não conseguem garantir participação na triagem ou extração de dados. O framework, portanto, deve ser concebido para **um único revisor humano nas etapas de seleção, extração e julgamento**, ainda que haja apoio pontual em outras atividades. Não se deve planejar a solução com base em uma colaboração que não existe.

### 1.3. Motivação original

- Desenvolver uma revisão sistemática para um congresso de 2027, cujo nome e prazo ainda não foram informados nesta discussão.
- Posteriormente, tentar publicar o artigo completo.
- Evitar investir meses em uma investigação que possa ser rejeitada por incompatibilidade metodológica previsível.
- Preservar a integridade científica: nunca declarar a existência de dois revisores humanos quando apenas um realizou a avaliação.
- Criar um procedimento reutilizável, auditável e passível de investigação empírica, que possa ajudar outros pesquisadores com restrições semelhantes.

A busca por reconhecimento não pressupõe que toda revisão sistemática seja superior a todo estudo ecológico. A relevância da pergunta, a validade dos métodos e a contribuição científica são determinantes. Outros desenhos individuais, como análises de microdados, séries temporais interrompidas, farmacovigilância, estudos de sobrevida e reanálises de ensaios, também foram discutidos como possibilidades de diversificação, mas não substituem o objetivo deste projeto.

## 2. Problema metodológico e referenciais

### 2.1. Condução versus relato versus avaliação crítica

| Referencial | Função |
|---|---|
| Cochrane Handbook e MECIR | Orientações e padrões de condução de revisões de intervenções |
| PRISMA 2020 | Relato transparente e completo de revisões sistemáticas |
| PRISMA-P | Relato de protocolos de revisões sistemáticas |
| PRISMA-S | Relato das buscas bibliográficas |
| PRESS | Revisão técnica por pares das estratégias de busca |
| AMSTAR 2 | Avaliação crítica de revisões sistemáticas de intervenções |
| ROBIS | Avaliação do risco de viés de revisões sistemáticas |
| GRADE | Avaliação da certeza de um corpo de evidências, conforme aplicabilidade |

PRISMA não é um certificado de validade metodológica. Uma revisão pode relatar integralmente que a triagem, extração e avaliação de risco de viés foram realizadas por uma única pessoa e, ainda assim, possuir fragilidades relevantes.

A discussão destacou que o padrão Cochrane recomenda fortemente duplicidade na triagem inicial e exige avaliação independente por duas pessoas para a decisão definitiva de elegibilidade; a extração dos dados de desfechos e os julgamentos de risco de viés também demandam atenção à independência. As exigências exatas devem ser verificadas nos capítulos e padrões aplicáveis à revisão, não extrapoladas a todos os periódicos ou desenhos.

A ausência de um segundo revisor não é automaticamente uma infração ética nem impede toda submissão, mas aumenta o risco de erro e pode ser incompatível com critérios editoriais específicos. Uma publicação em periódico de alto impacto não pode ser garantida.

### 2.2. Principais ameaças à validade

- Exclusão equivocada de estudos relevantes, sobretudo na triagem inicial.
- Aplicação inconsistente dos critérios de elegibilidade.
- Erros de transcrição, conversão, identificação de grupos e interpretação de resultados.
- Dupla contagem de participantes ou de múltiplos relatos de um mesmo estudo.
- Julgamentos subjetivos de risco de viés e certeza das evidências.
- Vieses sistemáticos que persistem mesmo após repetir a própria avaliação.
- Consequências desses erros sobre estimativas combinadas e conclusões clínicas.

Estudos metodológicos citados na conversa (Waffenschmidt et al., 2019; Gartlehner et al., 2020) apontam perdas de estudos relevantes na triagem individual. Foram discutidos valores ilustrativos derivados desses trabalhos, como medianas de 3% e 13% em grupos com diferentes experiências. Esses números não devem ser tratados como taxas universais de erro ou utilizados como margens de aceitação sem consulta aos artigos originais.

### 2.3. Princípio central

> Transparência é necessária, mas não suficiente. Ela permite identificar, avaliar e corrigir limitações; não elimina, por si só, erros ou vieses.

## 3. Alternativas discutidas

| Alternativa | Discussão e situação atual |
|---|---|
| Segundo revisor externo / parceria recíproca | Preferível sob a ótica da independência metodológica, porém indisponível nas condições informadas. Não será pressuposto do projeto. |
| Participação pontual dos professores em seleção e extração | Inicialmente sugerida, depois descartada por indisponibilidade expressa. |
| Rapid review | Recomendações de 2024 admitem certos métodos abreviados, inclusive avaliação duplicada de amostras iniciais e verificações posteriores. Ainda exigem participação humana adicional em procedimentos relevantes. Não resolve a restrição absoluta e requer justificativa própria. |
| Flexibilizações reconhecidas no AMSTAR 2 | Alguns critérios admitem avaliação independente de amostra e concordância mínima de 80%, mas exigem duas pessoas. Instrumento de avaliação crítica, não autorização universal para conduzir revisões individuais. |
| Revisão integrativa | Possui finalidade e metodologia próprias. Não é plano B automático para uma revisão sistemática rejeitada. |
| Revisão de escopo | Responde perguntas diferentes e também pode requerer revisores independentes, conforme orientação JBI. |
| Revisão sistemática individual sem controles adicionais | Operacionalmente possível, mas com fragilidades importantes. |
| Revisão individual com mecanismos adicionais de qualidade | Alternativa a desenvolver e avaliar, sem alegar equivalência à duplicidade humana. |
| IA como segundo revisor humano | Inaceitável como descrição de autoria ou de duplicidade humana. |
| IA como instrumento de controle de qualidade | Possibilidade legítima a investigar, com supervisão humana, validação por tarefa e relato completo. |

## 4. Evolução da proposta e decisões

### 4.1. Fase inicial — como publicar revisões individuais?

A conversa começou pela dúvida sobre como produzir revisões sistemáticas diante da exigência de dois revisores e do risco de rejeição editorial. Foram discutidas colaboração, métodos abreviados e mecanismos de mitigação. Após esclarecimento da indisponibilidade absoluta de um segundo revisor, o problema passou a ser formulado considerando essa restrição como inegociável.

### 4.2. Segunda fase — padronizar o controle de qualidade

Foram propostos pré-registro, auditoria das exclusões, repetição de avaliações, reextração, registro de fontes, controle assistido por IA, documentação de risco de viés e reprodutibilidade computacional. A proposta não substitui uma segunda pessoa; pretende reduzir determinados erros.

### 4.3. Terceira fase — reduzir o risco editorial antes de investir

Surgiu a proposta de mapear o congresso, delimitar perguntas clinicamente relevantes e investigar periódicos compatíveis antes de iniciar a pesquisa. Foi discutida a existência de revisões de autoria única e de exemplos com triagem e extração individuais. Autoria única, entretanto, não comprova que a seleção tenha sido conduzida por uma só pessoa, e precedentes não garantem aceitação futura.

### 4.4. Quarta fase — desenvolver um framework próprio

O pesquisador propôs consolidar os procedimentos em um protocolo padronizado e citável, aplicável a revisões futuras e potencialmente validável. A proposta recebeu o nome provisório **SURE-QC**, integrando uma linha clínica e uma linha de metapesquisa.

### 4.5. Quinta fase — separar publicação de validação

Inicialmente, foi sugerido registrar uma versão, realizar um piloto, submeter um artigo metodológico e desenvolver a revisão clínica paralelamente à avaliação ampliada. O pesquisador questionou o risco de o método posteriormente se mostrar ineficaz e comprometer trabalhos anteriores.

A recomendação foi então reformulada: a aplicação clínica deveria ser condicionada a uma avaliação empírica prévia satisfatória dos componentes relevantes. A publicação em periódico não é condição obrigatória para aplicar um método já avaliado, nem é prova suficiente de eficácia metodológica.

### 4.6. Sexta fase — preservar a missão original

O pesquisador ressaltou que o projeto não deveria abandonar a finalidade de desenvolver uma solução para revisões individuais. Consolidou-se a distinção entre **propósito de desenvolvimento** e **hipótese de eficácia**: criar um framework que ajude pesquisadores é o objetivo; determinar empiricamente em que medida ele ajuda é a responsabilidade científica.

### 4.7. Síntese das reformulações

| Proposta inicial | Reformulação atual |
|---|---|
| Recrutar um segundo revisor | Assumir a indisponibilidade de um segundo revisor humano. |
| Usar IA como alternativa operacional | Investigar IA como ferramenta de apoio, não como substituta humana nem componente indispensável. |
| Registrar o protocolo e começar a revisão | Desenvolver, testar, congelar a versão experimental e avaliar antes da aplicação clínica. |
| Aplicar o framework enquanto ocorre sua validação | Priorizar critérios de progressão antes de usar o método em revisões clínicas. |
| Desenvolver um protocolo para provar que funciona | Desenvolver uma solução e submetê-la a testes que possam inclusive refutar sua eficácia. |
| Considerar eventual revisão integrativa como saída | Preservar o delineamento adequado à pergunta; não mudar o rótulo para contornar rejeições. |
| Usar OSF como ambiente de trabalho completo | Separar registro imutável, trabalho operacional e depósito científico, diante das mudanças de plataforma discutidas. |

## 5. Identidade científica do SURE-QC

**Nome provisório:** SURE-QC Framework — *Single-Reviewer Systematic Reviews with Enhanced Quality Control*.

**Denominação em português:** framework metodológico para revisões sistemáticas conduzidas por um único revisor humano com mecanismos ampliados de controle de qualidade.

**Missão:** desenvolver uma abordagem estruturada para pesquisadores que enfrentam restrições de recursos humanos, buscando ampliar as possibilidades de produção de sínteses de evidências metodologicamente responsáveis.

**Objetivo geral preliminar:** desenvolver e avaliar empiricamente um framework metodológico padronizado destinado a aprimorar a confiabilidade, a transparência e a reprodutibilidade de revisões sistemáticas conduzidas por um único revisor humano, mediante mecanismos de prevenção, detecção e correção de erros.

**Hipótese de trabalho:** a adoção de mecanismos adicionais de controle de qualidade pode reduzir erros associados à condução individual em comparação com um fluxo individual sem esses mecanismos.

**Perguntas científicas:**

1. Quais mecanismos reduzem erros de seleção, extração e julgamento na condução individual?
2. Qual é a magnitude dessa redução e sua incerteza?
3. Qual é o custo operacional em tempo, esforço e recursos?
4. Em quais contextos o framework apresenta desempenho aceitável ou insuficiente?
5. Em que medida os resultados se aproximam das decisões produzidas por revisores independentes, usadas como referência externa?
6. Os resultados podem ser reproduzidos por outros pesquisadores e em outros tipos de revisão?

O nome, sigla, missão, formulação das perguntas e escopo são provisórios. A originalidade e a existência de métodos semelhantes devem ser investigadas antes de alegar novidade científica.

### Posicionamento

O SURE-QC não se propõe, neste estágio, a substituir o padrão Cochrane ou demonstrar equivalência universal à revisão em duplicidade. O comparador inicial preferencial é a condução individual convencional. A duplicidade humana é referencial metodológico e poderá fornecer decisões externas para avaliação, reconhecendo que também está sujeita a erros.

## 6. Arquitetura conceitual do framework

### 6.1. Seis pilares propostos

| Pilar | Função |
|---|---|
| Padronização | Procedimentos e algoritmos decisórios definidos antes da pesquisa. |
| Redundância | Reavaliação e reextração em momentos distintos, sem confundir repetição com independência humana. |
| Automação assistida | IA e controles computacionais como apoio, quando avaliados e adequados. |
| Rastreabilidade | Reconstrução de decisões, fontes, alterações e resultados. |
| Auditoria metodológica | Critérios de conclusão e verificações antes de avançar. |
| Ciência aberta | Pré-registro, documentação, versionamento, acesso e reprodutibilidade. |

### 6.2. Níveis adaptativos — hipótese de arquitetura

| Procedimento | Básico | Ampliado | Intensivo |
|---|---|---|---|
| Pré-registro e rastreabilidade | Integral | Integral | Integral |
| Auditoria computacional | Sim | Sim | Sim |
| IA | Conforme avaliação e aplicabilidade | Conforme avaliação e aplicabilidade | Conforme avaliação e aplicabilidade |
| Reavaliação das exclusões | Amostral, se sustentada por evidência | Ampliada | Integral |
| Reextração | Dados críticos | Ampliada | Integral |
| Verificações adicionais | Proporcionais ao risco | Ampliadas | Intensivas |

Essa estrutura é exploratória, não uma recomendação validada. Os níveis, regras de atribuição e mínimos obrigatórios não foram definidos. A complexidade da pergunta, subjetividade da elegibilidade, delineamento e impacto dos erros podem orientar essa decisão. Nenhum nível poderá ser recomendado quando as evidências indicarem insuficiência ou quando o padrão exigido pelo contexto não admitir revisor único.

### 6.3. Princípios de desenho

- Modularidade: um componente pode ser avaliado, modificado ou abandonado sem invalidar automaticamente todos os demais.
- Independência tecnológica: o framework não deve depender de uma marca, modelo ou versão específica de IA sem justificativa.
- Viabilidade operacional: o ganho metodológico precisa ser ponderado com o tempo, custo e esforço de uma única pessoa.
- Escopo explícito: especificar a quais tipos de revisão e condições de aplicação os resultados se referem.
- Honestidade: não apresentar procedimentos experimentais como validados, nem confundir concordância, transparência ou melhora com validade suficiente.

## 7. Plano diretor do manual operacional

O primeiro produto será um manual de procedimentos operacionais padronizados (SOP), antes da redação de um artigo metodológico. O manual deve ser suficientemente preciso para orientar cada decisão e possibilitar auditoria por terceiros.

### 7.1. Módulos previstos

| Nº | Módulo | Questões centrais |
|---|---|---|
| 01 | Fundamentação e escopo | Definição, objetivos, aplicabilidade, limitações e contraindicações. |
| 02 | Governança metodológica | Responsabilidades, autoria, integridade, conflitos, versões e decisões. |
| 03 | Viabilidade científica | Originalidade, lacuna, volume de estudos, viabilidade operacional e editorial. |
| 04 | Planejamento da pesquisa | PICO ou estrutura apropriada, elegibilidade, desfechos e registro. |
| 05 | Estratégias de busca | Bases, descritores, operadores, filtros, validação, atualização e buscas complementares. |
| 06 | Gerenciamento bibliográfico | Importação, deduplicação, identificadores, relatos associados e rastreabilidade. |
| 07 | Triagem de títulos e resumos | Critérios operacionalizados, calibração, categorias e incertezas. |
| 08 | Controle assistido por IA | Avaliação por tarefa, prompts, modelos, versões, divergências e suspensão. |
| 09 | Avaliação intra-avaliador | Intervalo, mascaramento das decisões anteriores, reavaliação e concordância. |
| 10 | Elegibilidade de textos completos | Recuperação, idiomas, critérios, exclusões e justificativas. |
| 11 | Extração de dados | Formulários, reextração, fontes, dados ausentes, inconsistências e verificações. |
| 12 | Risco de viés | Instrumentos, julgamento, justificativas e controle de qualidade. |
| 13 | Síntese sem meta-análise | Agrupamento, apresentação e síntese estruturada. |
| 14 | Síntese quantitativa | Medidas de efeito, modelos, heterogeneidade, dependência e conversões. |
| 15 | Análises adicionais | Sensibilidade, subgrupos, metarregressão e vieses de disseminação. |
| 16 | Certeza das evidências | GRADE, julgamentos e tabelas de resumo de achados, quando aplicável. |
| 17 | Ciência aberta | Repositórios, licenças, anonimização, documentação e versões. |
| 18 | Desvios e contingências | Emendas, problemas inesperados, justificativas e análise de impacto. |
| 19 | Relato e publicação | PRISMA, PRISMA-S, limitações, dados e submissão. |
| 20 | Auditoria e avaliação do framework | Desempenho, progressão, reavaliação de versões e validação. |

### 7.2. Estrutura obrigatória proposta para cada módulo

1. Objetivo e escopo.
2. Fundamentação científica e referências.
3. Entradas e pré-requisitos.
4. Procedimento operacional, em etapas numeradas.
5. Algoritmos de tomada de decisão.
6. Contingências e procedimento de exceção.
7. Indicadores e controles de qualidade.
8. Critério de conclusão e progressão.
9. Arquivos e evidências que deverão ser produzidos.
10. Limitações residuais e condições de não aplicabilidade.

Cada procedimento deverá ser classificado como recomendação existente, adaptação sustentada por literatura ou proposta experimental a avaliar. O pesquisador deve compreender e ser capaz de defender a justificativa de cada decisão.

## 8. Procedimentos preliminares por etapa

Os procedimentos a seguir foram discutidos como candidatos. Não constituem regras finais; parâmetros numéricos, frequência de auditoria e critérios de decisão dependem de fundamentação e testes.

### 8.1. Planejamento e busca

- Realizar investigação exploratória de revisões publicadas, protocolos em andamento e quantidade de estudos potencialmente elegíveis antes do início formal.
- Priorizar perguntas objetivas, populações delimitadas, delineamentos compatíveis e desfechos clínicos definidos, sem restringir artificialmente a busca para reduzir o trabalho ou obter significância.
- Registrar PICO, critérios, desfechos, bases, estratégias, filtros, datas, hierarquias de decisão e plano estatístico específico.
- Preservar exportações originais, estratégias completas, registros de busca, identificadores e log de deduplicação.
- Utilizar busca de citações e registros de estudos quando aplicável; estabelecer regras para atualização das buscas.
- Quando uma revisão PRESS independente não estiver disponível, não afirmar que a busca foi revisada por pares; investigar alternativas de conferência e relatar a limitação.

### 8.2. Triagem inicial e controle de qualidade

Fluxo candidato:

```mermaid
flowchart TD
    A[Registros deduplicados] --> B[Triagem humana inicial]
    A --> C[Verificação automatizada, se previamente avaliada]
    B --> D[Comparação de decisões]
    C --> D
    D --> E[Reavaliar divergências e exclusões conforme regras]
    E --> F[Registrar decisão humana e justificativa]
    F --> G[Leitura integral dos registros potencialmente elegíveis]
```

A ferramenta automatizada não deve receber as classificações humanas anteriores quando o objetivo for obter uma avaliação separada. Ainda assim, não se pode presumir independência estatística, pois ambos podem reproduzir os mesmos vieses.

- Utilizar classificação conservadora: dúvida razoável na triagem inicial encaminha o registro para leitura integral.
- Não utilizar ausência de resumo como motivo automático de exclusão.
- Não excluir estudos exclusivamente por decisão da IA no fluxo preliminar discutido.
- Preservar resultados brutos, versões do modelo, prompts, configurações disponíveis e decisões finais.
- Estabelecer regra de contingência se o serviço deixar de funcionar, mudar de versão ou produzir resultados inconsistentes.
- Avaliar previamente o desempenho da IA na tarefa e no contexto em que será usada. Não escolher o modelo pela melhor aparência dos resultados depois de consultar o conjunto de teste.

### 8.3. Reavaliação intra-avaliador

Foi sugerida uma segunda avaliação em momento distinto, com registros reordenados e sem acesso às decisões anteriores. O intervalo, extensão da reavaliação (amostral ou integral), regras de discrepância e critérios de conclusão permanecem pendentes.

O Kappa de Cohen pode quantificar a consistência entre duas avaliações categóricas; deve ser acompanhado de medidas relevantes de discordância, sobretudo quando existem poucas inclusões. Concordância elevada não demonstra correção das classificações, nem substitui concordância interavaliadores. Avaliações repetidas da mesma pessoa continuam sujeitas a memória e vieses compartilhados.

### 8.4. Texto completo e elegibilidade

- Documentar tentativas de obtenção de textos completos e contatos previstos.
- Aplicar critérios e hierarquia de motivos de exclusão previamente definidos.
- Identificar múltiplos relatos do mesmo estudo e evitar dupla contagem.
- Distinguir registro, relatório e estudo, inclusive para o fluxograma PRISMA.
- Registrar decisão, motivo, data, fonte e reavaliação, quando prevista.
- Diferenciar texto não recuperado de texto avaliado e excluído.

### 8.5. Extração e auditoria de dados

O formulário deverá conter campos padronizados, dicionário de dados, identificadores, regras de preenchimento e trilha da origem de cada dado crítico.

| Estudo (fictício) | Variável | Valor | Origem | Status |
|---|---|---:|---|---|
| A | N intervenção | 120 | p. 4, Tabela 1 | Conferido |
| A | N controle | 118 | p. 4, Tabela 1 | Conferido |
| A | Eventos intervenção | 15 | p. 6, Tabela 2 | Conferido |
| B | Média pós-intervenção | 7,4 | p. 8, Tabela 3 | Conferido |
| B | Desvio-padrão | 2,1 | p. 8, Tabela 3 | Conferido |

Proposta de dupla passagem pelo mesmo pesquisador: primeira extração; segunda extração sem consulta à primeira; comparação automatizada das bases; resolução de discrepâncias nas fontes originais; preservação das duas versões e da base final verificada. A extensão da reextração e a definição de dados críticos ainda devem ser estabelecidas.

A auditoria deve verificar grupos invertidos, unidade de medida, denominadores, eventos incompatíveis, tempos de seguimento, duplicidade de participantes, erros entre erro-padrão e desvio-padrão e transformações não documentadas. A IA pode sinalizar inconsistências, mas os valores utilizados devem ser conferidos no artigo original. A conferência estatística do professor não substitui a extração independente.

### 8.6. Risco de viés e certeza das evidências

Selecionar instrumentos compatíveis com o delineamento e a versão vigente: RoB 2 para ensaios randomizados; ROBINS-I para estudos não randomizados de intervenções; QUADAS para acurácia diagnóstica, conforme versão aplicável; instrumentos JBI para perguntas e desenhos pertinentes; AMSTAR 2 ou ROBIS para avaliações de revisões, segundo a finalidade.

Cada julgamento deverá possuir justificativa, evidência de suporte, localização na fonte e registro de eventual revisão. O instrumento e o nível de avaliação (por estudo, resultado ou desfecho) dependerão de sua orientação. Aplicar GRADE quando apropriado à pergunta, documentando os julgamentos sem presumir que os controles individuais eliminem incertezas.

### 8.7. Síntese e meta-análise

A meta-análise não é obrigatória. A decisão de combinar estudos dependerá de compatibilidade clínica, metodológica e estatística, não da possibilidade de encontrar resultado significativo.

O protocolo específico deve definir medidas de efeito, critérios de agrupamento, modelos, estimadores, tratamento de heterogeneidade, dependência entre estimativas, desfechos e tempos de seguimento, dados ausentes, análises de sensibilidade e condições para subgrupos, metarregressão ou avaliação de vieses de disseminação. Quando não for apropriado combinar, utilizar síntese estruturada, considerando SWiM quando aplicável.

Preservar scripts em R, base analítica, parâmetros, versões dos pacotes, `renv.lock`, `sessionInfo()` e resultados gerados. O professor poderá apoiar o planejamento, execução e interpretação, conforme sua disponibilidade efetiva.

## 9. Matriz preliminar de contingências

| Evento potencial | Resposta candidata a especificar no manual |
|---|---|
| IA e humano discordam | Reavaliar fontes e registrar decisão humana justificada. |
| IA instável, indisponível ou alterada | Suspender uso, aplicar alternativa predefinida, registrar incidente e reavaliar impacto. |
| Resumo indisponível | Encaminhar à avaliação integral, quando potencialmente elegível. |
| Texto integral indisponível | Buscar fontes alternativas e contatos previstos; documentar não recuperação. |
| Idioma não dominado | Procedimento de tradução, conferência e registro das limitações. |
| Múltiplas publicações do mesmo estudo | Vincular relatos, definir hierarquia de fontes e evitar dupla contagem. |
| Dados apresentados somente em gráficos | Avaliar digitalização, verificar precisão e documentar método. |
| Mediana em vez de média | Verificar pressupostos e métodos de conversão; prever sensibilidade. |
| Desvio-padrão não informado | Recuperação, cálculo válido, contato, imputação justificada ou não combinação. |
| Escalas distintas para o mesmo desfecho | Avaliar equivalência do construto e medida padronizada, se pertinente. |
| Múltiplos tempos de seguimento | Aplicar janelas e hierarquia predefinidas. |
| Múltiplos braços ou medidas dependentes | Método que evite dupla contagem e trate dependência. |
| Dados discordantes entre relatos | Hierarquia de fontes, contato e registro da resolução. |
| Estudos clinicamente incompatíveis | Não combinar quantitativamente. |
| Poucos ou nenhum estudo elegível | Relatar a evidência disponível; não alterar a elegibilidade para criar resultados. |
| Heterogeneidade elevada | Investigar fontes e adequação da síntese conforme plano. |
| Resultado não significativo ou contrário à hipótese | Preservar métodos, relatar achados e interpretar incerteza. |
| Erro detectado após análise | Registrar, corrigir, reexecutar scripts e avaliar impacto. |
| Mudança inevitável após registro | Emenda datada, motivada e distinguida de análise originalmente prevista. |
| Perda ou corrupção de arquivo | Restaurar backup e verificar integridade e histórico. |
| Material não redistribuível | Preservar em área privada; publicar somente referências e derivados permitidos. |
| Identificação do autor em avaliação cega | Sanitizar arquivos e seguir orientação editorial; não ocultar registros exigidos. |

### Exemplo de hierarquia para dados ausentes

Consultar artigo, suplementos, registros e relatos associados → verificar se existe cálculo metodologicamente válido → registrar origem e transformação quando possível → contatar autores conforme plano → caso permaneça indisponível, aplicar imputação predefinida e justificada ou não incluir na síntese quantitativa correspondente. A ausência de um dado não implica automaticamente exclusão do estudo da revisão.

Não será possível antecipar todos os problemas. O objetivo é prever contingências plausíveis e definir como registrar situações genuinamente inesperadas, sem alterações retrospectivas motivadas por resultados desejados.

## 10. Desenvolvimento, teste e avaliação empírica

### 10.1. Diferenciar as etapas

| Etapa | Finalidade | O que não demonstra |
|---|---|---|
| Desenvolvimento conceitual | Fundamentar e estruturar o método. | Eficácia. |
| Teste operacional | Verificar se os instrumentos e processos funcionam. | Desempenho generalizável. |
| Piloto | Estimar viabilidade e identificar problemas preliminares. | Validação definitiva. |
| Avaliação empírica em dados reservados | Estimar desempenho do método congelado nas condições testadas. | Equivalência universal ou desempenho de outros revisores. |
| Avaliação externa | Investigar transferência para outros dados, contextos e, futuramente, pesquisadores. | Eliminação de todas as limitações. |
| Publicação em periódico | Disseminar resultados e submetê-los à avaliação por pares. | Validação automática ou aceitação de futuras revisões. |

A aplicação clínica não deverá ser o primeiro experimento do framework. A linha metodológica precisa produzir evidências suficientes para justificar os componentes utilizados na linha clínica.

### 10.2. Desenho preliminar do estudo metodológico

Foi proposta uma avaliação comparativa com dados provenientes de revisões previamente realizadas e com decisões de seleção disponibilizadas. O SYNERGY Dataset, associado à Universidade de Utrecht e ao ASReview, foi discutido como fonte potencial de registros e classificações. A conversa mencionou uma versão com 26 revisões, 169.288 registros e 2.834 incluídos; números, versão, licença, definição dos rótulos e critérios de referência deverão ser confirmados antes de uso.

| Condição | Descrição |
|---|---|
| A — Referência externa | Decisões originais de uma revisão anterior, cuja qualidade e processo de avaliação deverão ser verificados. |
| B — Comparador principal | Triagem ou extração individual convencional, sem os controles adicionais investigados. |
| C — Intervenção metodológica | Triagem ou extração individual acrescida dos procedimentos SURE-QC congelados. |

As três condições são estratégias comparativas, não necessariamente três grupos independentes. Uma comparação pareada pode ser apropriada quando as mesmas unidades são avaliadas antes e depois do controle de qualidade. No entanto, memória, prática e ordem de aplicação podem influenciar os resultados. O desenho específico deverá tratar essas ameaças e definir se a comparação estima o benefício incremental de uma auditoria ou o desempenho de fluxos completos.

O estudo de referência deve possuir critérios de elegibilidade recuperáveis, rótulos correspondentes à etapa analisada e qualidade documentada. Um registro excluído após leitura integral, por exemplo, não é automaticamente um falso positivo da triagem inicial. Também é necessário distinguir a recuperação de registros da recuperação de estudos únicos.

### 10.3. Separação dos dados

```mermaid
flowchart TD
    A[Seleção de conjuntos externos] --> B[Conjunto de desenvolvimento]
    A --> C[Conjunto de avaliação reservado]
    B --> D[Calibração, revisão de prompts e formulários]
    D --> E[Congelamento da versão experimental]
    E --> F[Registro prospectivo do estudo de avaliação]
    F --> G[Aplicação aos dados reservados]
    C --> G
    G --> H[Comparação com referência e critérios de progressão]
    H --> I{Desempenho aceitável?}
    I -->|Sim| J[Aplicação condicionada ao escopo avaliado]
    I -->|Não ou inconclusivo| K[Reformular, suspender ou abandonar componente]
    K --> L[Nova avaliação em dados ainda não utilizados]
```

Os conjuntos devem ser separados preferencialmente no nível da revisão, e não apenas de registros individuais, para reduzir vazamento de informação entre desenvolvimento e teste. O pesquisador deve permanecer mascarado quanto aos rótulos de referência enquanto realiza as avaliações. A própria IA pode ter sido exposta a artigos ou revisões em seu treinamento; essa possibilidade precisa ser investigada e discutida, especialmente em conjuntos públicos. A escolha de ferramentas, prompts e parâmetros não deve ser orientada pelos resultados do conjunto reservado.

Caso o método seja modificado após análise do desempenho no conjunto de avaliação, esse conjunto passa a informar o desenvolvimento. Uma nova avaliação confirmatória requer dados independentes ainda não utilizados para os ajustes.

### 10.4. Desfechos e indicadores candidatos

| Domínio | Indicadores a considerar |
|---|---|
| Triagem | Sensibilidade, especificidade, falsos negativos, precisão, valor preditivo negativo, F1-score e carga de trabalho. |
| Elegibilidade final | Exclusões indevidas de estudos, razões e relevância clínica dos estudos perdidos. |
| Extração | Erros por campo ou estudo, gravidade, discrepâncias corrigidas e erros novos introduzidos. |
| Risco de viés | Concordância por domínio, discrepâncias de julgamento e justificativas. |
| Síntese | Diferença entre estimativas combinadas, intervalos de confiança, mudanças de interpretação e impacto dos estudos perdidos. |
| Reprodutibilidade | Consistência intra-avaliador e computacional; Kappa e outras medidas de concordância pertinentes. |
| Eficiência | Tempo ativo e total, custo financeiro, esforço e número de registros que exigem reavaliação. |

Exemplos de fórmulas para triagem, tomando a referência como comparador:

- Sensibilidade = VP / (VP + FN).
- Taxa de falsos negativos = FN / (VP + FN).
- Especificidade = VN / (VN + FP).
- Precisão ou valor preditivo positivo = VP / (VP + FP).
- Valor preditivo negativo = VN / (VN + FN).
- F1 = 2 × precisão × sensibilidade / (precisão + sensibilidade).
- Kappa = (concordância observada − concordância esperada ao acaso) / (1 − concordância esperada ao acaso).

VP: verdadeiro positivo; VN: verdadeiro negativo; FP: falso positivo; FN: falso negativo, sempre definidos em relação ao padrão de referência adotado. Essas medidas não certificam a qualidade da referência. O valor preditivo negativo depende da proporção de estudos elegíveis, e uma elevada concordância pode mascarar erros relevantes em uma base muito desbalanceada.

### 10.5. Exemplo numérico hipotético

| Cenário | Estudos elegíveis de referência | Recuperados | Perdidos | Sensibilidade |
|---|---:|---:|---:|---:|
| Condução individual | 100 | 87 | 13 | 87% |
| Condução individual com SURE-QC | 100 | 98 | 2 | 98% |

Ganho absoluto de sensibilidade: 11 pontos percentuais. Redução relativa do número de perdas: (13 − 2) / 13 = 84,6%. Esse resultado seria promissor, mas não demonstra sozinho suficiência clínica, equivalência ou generalização. Os números são fictícios e não são metas de aprovação.

### 10.6. Planejamento estatístico ainda necessário

- Definir a unidade de análise e o estimando primário para cada módulo.
- Considerar agrupamento de registros e estudos dentro de revisões e dependência de avaliações pareadas.
- Estimar intervalos de confiança apropriados, variabilidade entre revisões e impacto de erros críticos.
- Definir tamanho amostral, critérios de seleção das revisões e análises de sensibilidade antes da avaliação.
- Justificar eventuais margens de não inferioridade ou equivalência; ausência de diferença estatisticamente significativa não prova equivalência.
- Estabelecer se cada mecanismo adicional pode ser avaliado separadamente e como mensurar tempo e custo.
- Documentar limitações de rótulos, disponibilidade de dados, vazamento, ordem de avaliação, aprendizado e viés do desenvolvedor.

Como o único avaliador humano disponível é o próprio idealizador, a avaliação inicial estima o desempenho do **framework aplicado por Pedro Lucas**. Mesmo usando revisões externas, não será possível afirmar que o desempenho se generaliza a outros revisores. Uma avaliação externa por outros pesquisadores seria desejável futuramente, mas não é pressuposto para iniciar o estudo individual.

## 11. Critérios de progressão e consequências de falhas

### 11.1. Critérios go/no-go

Antes da avaliação formal, devem ser estabelecidos desfechos primários, margens aceitáveis, critérios de progressão e regras para resultados inconclusivos. Não foram definidos valores mínimos de sensibilidade, Kappa, taxa de erros ou custo nesta discussão. Tais parâmetros devem ser justificados pela literatura, pelo contexto de uso, pelo impacto potencial de erros e pela incerteza das estimativas.

A decisão deverá combinar desempenho absoluto, benefício incremental, gravidade dos erros e viabilidade. Um procedimento que melhore a triagem individual ainda pode permanecer insuficiente para aplicação clínica.

| Resultado | Decisão proposta |
|---|---|
| Desempenho satisfatório, com incerteza aceitável, nos módulos relevantes | Considerar aplicação condicionada ao escopo avaliado e às exigências editoriais. |
| Resultado satisfatório em apenas alguns módulos | Preservar componentes sustentados; não presumir validação integral; avaliar os restantes antes de aplicação. |
| Melhora relativa, mas desempenho absoluto insuficiente | Não avançar com aquele fluxo; investigar e reformular. |
| Ausência de melhora | Investigar se o procedimento justifica seu custo e esforço; abandonar se não houver sustentação. |
| Desempenho inferior | Suspender componente e investigar causas. |
| Evidência inconclusiva | Ampliar avaliação ou restringir o escopo; não declarar suficiência. |

Mesmo resultados favoráveis não tornam o framework equivalente ao padrão Cochrane, não eliminam vieses compartilhados e não obrigam periódicos a aceitá-lo.

### 11.2. E se o método falhar?

O fracasso de um componente pode levar à reformulação, substituição ou remoção, sem necessariamente invalidar outros componentes. Se o conjunto de controles se mostrar insuficiente, a missão de desenvolver uma solução continuará legítima, mas a versão investigada não deverá ser apresentada como adequada.

Resultados negativos também podem produzir conhecimento publicável, se a pesquisa metodológica for rigorosa e relevante. Entretanto, essa possibilidade não garante a publicação nem resolve necessariamente a restrição de recursos humanos que originou o projeto.

### 11.3. Repercussão sobre trabalhos já produzidos

Caso uma falha seja descoberta após o uso do método, cada revisão afetada precisará ser investigada individualmente. Um desempenho insatisfatório em determinado teste não invalida automaticamente toda revisão anterior, mas pode comprometer sua confiabilidade.

| Situação | Conduta a considerar |
|---|---|
| Falha sem repercussão demonstrável em artigo anterior | Documentar avaliação e preservar evidências. |
| Erro pontual sem mudança relevante de conclusão | Corrigir e comunicar conforme necessário. |
| Erro que altera estimativas ou conclusões | Reanalisar e comunicar ao periódico. |
| Falha grave que torna os resultados não confiáveis | Avaliar, com o periódico, correção substancial ou retratação conforme orientação COPE. |

O versionamento permite localizar quais estudos utilizaram cada componente e versão. Transparência demonstra responsabilidade, mas não dispensa a correção de resultados afetados.

## 12. Registro, versionamento e infraestrutura de ciência aberta

### 12.1. Três documentos científicos distintos

| Documento | Conteúdo e finalidade |
|---|---|
| Manual metodológico geral SURE-QC | Procedimentos reutilizáveis, algoritmos, justificativas, controles, contingências, escopo e versão. |
| Protocolo da revisão clínica específica | Pergunta PICO, elegibilidade, bases, estratégias, desfechos, medidas de efeito e decisões específicas da revisão; identifica a versão exata do manual. |
| Protocolo do estudo de avaliação do SURE-QC | Hipóteses, desenho comparativo, dados de desenvolvimento e teste, indicadores, análise e critérios go/no-go. |

O manual geral não substitui o pré-registro de cada revisão, nem o planejamento prospectivo da pesquisa metodológica. O registro prospectivo não constitui validação nem revisão por pares.

### 12.2. Quatro funções da infraestrutura

| Função | Plataforma inicialmente proposta | Observações |
|---|---|---|
| Registro do manual geral e do estudo metodológico | OSF Registrations | Registros distintos, preservando versões e datas. |
| Registro de cada revisão clínica elegível | PROSPERO | Protocolo específico; OSF Registrations como alternativa se não elegível. |
| Trabalho operacional contínuo | Git privado, RStudio, armazenamento local e backup privado | Arquivos editáveis, histórico de alterações e cópias datadas. |
| Depósito científico para revisão por pares e publicação | Figshare ou Zenodo | Depósito privado/rascunho, acesso para avaliação e publicação de versão citável. |

Essas são funções distintas, não quatro pesquisas diferentes. Não é necessário duplicar todos os depósitos em Figshare e Zenodo. O uso de GitHub não é obrigatório; Git local com backup pode cumprir parte da função. O histórico Git é útil, porém alterável, e não substitui o pré-registro.

### 12.3. OSF — registro, não pasta operacional

A discussão anterior reportou uma transição do OSF Projects, com encerramento da criação de projetos/componentes em 16/11/2026 e passagem de projetos existentes para somente leitura em 19/02/2027, enquanto registros e embargos seriam preservados. **Essas datas e condições precisam ser confirmadas na documentação oficial antes da adoção definitiva da arquitetura.** O plano não depende de projetos editáveis no OSF.

A função de OSF Registrations será preservar uma versão datada do manual e dos protocolos. Foram discutidos embargo, links anonimizados para avaliação e DOI para registros públicos; os detalhes de acesso, duração de embargo e atualização devem ser reconfirmados.

Não se deve confundir a imutabilidade dos arquivos registrados com impossibilidade de produzir novas versões, registrar emendas ou criar registros relacionados. O objetivo é preservar o que foi decidido em cada momento.

### 12.4. Versionamento proposto

| Versão | Finalidade |
|---|---|
| v0.1–v0.9 | Rascunhos privados e editáveis; desenvolvimento, simulações e testes operacionais. |
| v1.0 | Primeira versão experimental congelada e registrada para avaliação. Não é sinônimo de método validado. |
| v1.1 e seguintes | Modificações documentadas; necessidade de reavaliação definida conforme impacto. |
| v2.0 e seguintes | Reformulações substanciais, com registros vinculados e avaliação quando pertinente. |

Cada revisão deverá citar a versão específica efetivamente utilizada, incluindo data e identificador persistente quando disponível. Uma versão mais recente não altera retrospectivamente os métodos usados em trabalhos anteriores.

Exemplo ilustrativo em estilo Vancouver (adaptar nome bibliográfico, título, data e identificador reais):

> D'araújo PL. Single-Reviewer Systematic Reviews with Enhanced Quality Control (SURE-QC): a standardized methodological framework for resource-constrained research settings. Version 1.0 [methodological framework]. OSF; 2027. doi: [DOI real, quando atribuído].

O DOI de um depósito público torna o material citável, mas não equivale à publicação em periódico. Durante embargo ou avaliação cega, utilizar a forma de referência ou link permitidos pela política editorial. Não prometer que um registro embargado já terá DOI público.

### 12.5. PROSPERO — protocolo específico

O PROSPERO foi discutido como opção preferencial para revisões clínicas que atendam aos critérios vigentes. A elegibilidade de registros com apenas um revisor humano não foi confirmada inequivocamente; é uma verificação obrigatória antes do planejamento de registro. Caso seja incompatível, o protocolo específico poderá ser registrado no OSF.

O planejamento é registrar antes da triagem formal e da extração, não esperar o conhecimento dos resultados. A discussão esclareceu que o PROSPERO permite atualizações com histórico, conforme regras vigentes. Emenda metodológica não é sinônimo de manipulação retrospectiva quando é datada, justificada e relatada. O item 24c do PRISMA 2020 trata de alterações em relação ao registro ou protocolo.

| Conteúdo | Manual geral | Protocolo específico |
|---|---|---|
| Triagem, auditoria e procedimentos de IA | Regras e fundamentos | Configuração e aplicação efetivas |
| Dados ausentes e múltiplos relatos | Hierarquia e opções | Escolhas específicas |
| PICO, população, intervenção, comparador e desfechos | Orientação geral | Definição completa |
| Bases, estratégias, filtros e datas | Diretrizes | Especificação |
| Medidas de efeito, modelos e sensibilidade | Algoritmos e critérios | Escolhas justificadas |
| Equipe, recursos, cronograma e versão do método | Diretrizes | Descrição real |

### 12.6. Trabalho operacional e depósito final

1. Criar uma cópia privada do modelo de pastas para cada pesquisa.
2. Usar Git para scripts, documentação e arquivos textuais adequados ao versionamento; armazenar arquivos grandes ou restritos em ambiente privado com backup.
3. Registrar alterações com mensagens claras, datas, justificativas e identificadores. Preservar versões nos marcos de busca, triagem, extração e análise.
4. Ao preparar a submissão, exportar um pacote reproduzível e sanitizado, com README e manifesto.
5. Depositar no Figshare ou Zenodo como rascunho privado, conforme funcionalidades e regras confirmadas.
6. Compartilhar link de avaliação, preferencialmente anonimizado, quando o periódico permitir.
7. Preservar a versão submetida e documentar atualizações durante revisão por pares.
8. Publicar a versão final quando adequado à política editorial e de dados; associar o DOI do material ao artigo e aos registros.

A discussão apontou o Figshare como preferencial por oferecer links privados com opção de anonimização e mencionou 20 GB gratuitos de armazenamento privado. Zenodo foi considerado alternativa com rascunhos, reserva de DOI e novas versões. Limites, funcionalidades, visibilidade de metadados e permissões devem ser conferidos na documentação vigente antes de escolher a plataforma.

### 12.7. Anonimato, direitos e integridade

- O DOI em si não é o problema; o risco de identificação está na associação com metadados e conteúdo públicos.
- Um registro PROSPERO ou manual público pode revelar autoria. Seguir a política do periódico/congresso; avaliação cega não garante anonimato absoluto.
- Links anonimizados não removem nomes de dentro de arquivos, caminhos locais, metadados de PDF/Word, comentários, identificadores ORCID ou histórico Git.
- Não publicar artigos integrais protegidos, exportações cuja licença impeça redistribuição, credenciais, mensagens privadas ou dados pessoais desnecessários.
- Preservar uma cópia íntegra privada e uma cópia sanitizada para avaliação. Documentar o que não pode ser compartilhado e por quê.
- Acessibilidade e reprodutibilidade devem ser conciliadas com licenciamento e políticas de dados, inclusive de ferramentas de IA.

## 13. Modelo de repositório científico

A estrutura inicial de 15 áreas foi ampliada para 16 diretórios numerados de 00 a 15. Trata-se de um modelo reutilizável, não de arquivos já produzidos. Nomes em inglês foram mantidos para facilitar submissões internacionais.

```text
Systematic_Review_Project/
├── 00_Administration/
│   ├── README.md
│   ├── Research_Timeline.csv
│   └── Repository_Manifest.csv
├── 01_Protocol/
│   ├── SURE-QC_v1.0.pdf
│   ├── Study_Specific_Protocol.pdf
│   └── Registration_Information.txt
├── 02_Search_Strategies/
│   ├── PubMed_Search.txt
│   ├── Other_Database_Searches/
│   └── Search_Log.csv
├── 03_Raw_Records/
│   ├── Original_Search_Exports/
│   └── Deduplication_Log.csv
├── 04_Screening/
│   ├── Human_Screening.csv
│   ├── AI_Assisted_Screening.csv
│   ├── Intra_Reviewer_Assessment.csv
│   └── Screening_Conflicts.csv
├── 05_AI_Documentation/
│   ├── Prompt_Library/
│   ├── Model_Information.csv
│   └── AI_Outputs/
├── 06_Full_Text_Eligibility/
│   ├── Eligibility_Decisions.csv
│   ├── Excluded_Studies_Reasons.csv
│   └── Linked_Study_Reports.csv
├── 07_Data_Extraction/
│   ├── Data_Dictionary.csv
│   ├── First_Extraction.csv
│   ├── Second_Extraction.csv
│   ├── Extraction_Discrepancies.csv
│   └── Verified_Dataset.csv
├── 08_Risk_of_Bias/
│   ├── Assessment_Forms/
│   └── Judgment_Justifications.csv
├── 09_Statistical_Analysis/
│   ├── R_Scripts/
│   ├── Analysis_Dataset.csv
│   ├── renv.lock
│   └── Session_Info.txt
├── 10_Sensitivity_Analysis/
│   ├── Sensitivity_Scripts/
│   └── Sensitivity_Results/
├── 11_Certainty_of_Evidence/
│   ├── GRADE_Assessment/
│   └── Summary_of_Findings/
├── 12_Results/
│   ├── Tables/
│   ├── Figures/
│   ├── Forest_Plots/
│   └── PRISMA_Flowchart/
├── 13_Reporting/
│   ├── PRISMA_2020/
│   ├── PRISMA_S/
│   └── Manuscript/
├── 14_Amendments/
│   ├── Amendment_Log.csv
│   └── Deviation_Reports/
└── 15_Quality_Control/
    ├── Quality_Control_Checklist/
    ├── Audit_Reports/
    └── Final_Verification/
```

O exemplo não obriga o uso de PDF, CSV, R ou de todas as subpastas em qualquer revisão; o conteúdo dependerá do escopo. Se determinada etapa não for aplicável, registrar essa decisão em vez de produzir arquivos vazios ou resultados fictícios.

### 13.1. Conteúdo mínimo do README e do manifesto

O README deverá explicar pergunta, versão do framework, identificadores dos registros, organização das pastas, fluxo de dados, instruções de reprodução, ambiente computacional, restrições de acesso e licença dos materiais compartilháveis. O manifesto poderá registrar caminho relativo, descrição, origem, versão, data, status e identificador de integridade quando pertinente.

### 13.2. Log de alterações — modelo candidato

| Campo | Conteúdo |
|---|---|
| ID e data | Identificação única da decisão e momento. |
| Etapa e arquivo | Local em que a alteração ocorreu. |
| Versão anterior e nova | Rastreabilidade. |
| Decisão original | O que estava previsto. |
| Alteração e motivo | Justificativa metodológica. |
| Momento em relação aos resultados | Se os dados, classificações ou resultados já eram conhecidos. |
| Impacto | Consequências sobre análises e interpretações. |
| Ações corretivas | Reexecução, nova auditoria ou comunicação. |

### 13.3. Ferramentas discutidas

Rayyan para triagem, Zotero para gerenciamento bibliográfico, ASReview para priorização de registros com aprendizado de máquina, R/RStudio com `meta` ou `metafor` para análise, Git para versionamento e OSF/Figshare/Zenodo para funções de registro e depósito. A seleção final dependerá de acesso, custo, licenciamento e avaliação do desempenho. Nenhuma ferramenta foi considerada obrigatória nesta fase.

## 14. Autoria, transparência e relato

### 14.1. Papéis humanos

O pesquisador principal deverá ser reconhecido por suas contribuições efetivas. O professor de metodologia poderá ser coautor se cumprir todos os critérios de autoria do ICMJE, inclusive participação intelectual na revisão/redação, aprovação final e responsabilidade pelo trabalho. Correção exclusivamente ortográfica não constitui contribuição suficiente para autoria; pode ser reconhecida em agradecimentos, com consentimento.

Utilizar a taxonomia CRediT para explicitar contribuições, sem confundi-la com os critérios de elegibilidade de autoria. Não incluir IA como autora ou descrevê-la como segundo revisor humano. O número de autores não é equivalente ao número de revisores que selecionaram os estudos.

### 14.2. Redação metodológica preliminar

Os exemplos abaixo somente poderão ser utilizados se os procedimentos correspondentes forem efetivamente realizados, após substituição de expressões genéricas por detalhes operacionais.

**Seleção dos estudos:**

> A seleção foi conduzida por um único revisor humano mediante critérios de elegibilidade estabelecidos prospectivamente. Foram empregados mecanismos complementares de controle de qualidade, incluindo verificação assistida por inteligência artificial e reavaliação humana conforme procedimentos previamente definidos. As decisões finais permaneceram sob responsabilidade do revisor. Os procedimentos, ferramentas, versões, discrepâncias e justificativas foram documentados.

**Extração de dados:**

> Os dados foram extraídos por um único pesquisador mediante formulário padronizado e previamente testado. Foi realizada reextração dos dados críticos em momento distinto, seguida de comparação entre os registros e conferência das discrepâncias nas fontes originais.

**Limitações:**

> A seleção dos estudos, a extração de dados e a avaliação do risco de viés foram realizadas por um único revisor humano, o que pode aumentar a suscetibilidade a erros de classificação, transcrição e julgamento. Os mecanismos adicionais de controle de qualidade não substituem a avaliação independente por múltiplos revisores. O desempenho e o escopo de aplicabilidade do framework devem ser considerados na interpretação dos achados.

A revisão clínica deverá identificar o estágio real de avaliação do método, a versão utilizada e os resultados de desempenho relevantes, sem alegar equivalência ou validação além das evidências disponíveis.

## 15. Estratégia de publicação e congresso

### 15.1. Inverter a lógica editorial

Em vez de produzir a revisão completa e somente então escolher um periódico, investigar antecipadamente:

1. Congresso de 2027, edital, prazos, critérios e modalidades de trabalhos.
2. Perguntas clínicas potenciais, originalidade e viabilidade.
3. Periódicos de especialidade com escopo pertinente e instruções compatíveis.
4. Precedentes que descrevam explicitamente seleção e extração individuais, não apenas autoria única.
5. Consulta editorial prévia, quando a revista aceitar esse tipo de consulta.
6. Planos A, B e C com revistas legítimas e indexação, políticas, custos e exigências verificados.

O artigo bibliométrico sobre revisões de autoria única mencionado na conversa identificou publicações em diversos periódicos, e foram citados exemplos clínicos. Essas observações indicam possibilidade editorial, mas não fornecem probabilidade de aceitação nem garantia de que um manuscrito com revisor único será considerado. Os artigos originais e suas metodologias deverão ser verificados.

### 15.2. Modelo de consulta editorial (inglês)

**Subject:** Presubmission inquiry — single-reviewer systematic review and meta-analysis

> Dear Editorial Team,  
> I am a medical undergraduate student planning a systematic review addressing a clinically relevant research question within the scope of your journal. Due to limited institutional research resources, study selection, data extraction and risk-of-bias assessment would be conducted by a single human reviewer. The proposed methods include prospectively specified quality-control procedures, auditable data extraction, transparent reporting and open research materials, as appropriate. Statistical analysis would be supported by a faculty member with expertise in research methodology.  
> Before initiating the review, I would like to inquire whether your journal would consider a manuscript employing this approach, provided that the methods, supporting evidence and limitations are explicitly reported.  
> Thank you for your time and consideration.  
> Kind regards,  
> Pedro Lucas  
> Medical undergraduate student

Adaptar o texto ao estágio real de avaliação do framework, à pergunta específica e às políticas do periódico. Não prometer procedimentos que não tenham sido definidos ou executados. Uma resposta favorável não garante aceitação.

### 15.3. Linhas de produção científica

| Linha metodológica | Linha clínica |
|---|---|
| Fundamentação e construção do manual | Revisão de interesse clínico a definir formalmente |
| Protocolo do estudo de avaliação, eventualmente publicado | Protocolo específico registrado após critérios de progressão |
| Estudo piloto e avaliação empírica | Resumo para congresso de 2027, se houver viabilidade |
| Artigo metodológico com resultados favoráveis, desfavoráveis ou inconclusivos | Artigo completo, quando a qualidade permitir |
| Avaliação ampliada de módulos e eventual transferência a outros pesquisadores | Materiais reproduzíveis em repositório |

Foram sugeridas publicações sobre desenvolvimento, triagem, extração e impacto sobre meta-análises. Não é uma obrigação produzir quatro artigos distintos: combinar investigações quando fizer sentido científico e evitar fragmentação artificial. Um *Registered Report* pode ser considerado para a avaliação metodológica, caso exista periódico adequado, disponibilidade e aprovação editorial. Publicar um protocolo de avaliação antes do estudo é uma possibilidade, não condição para conduzi-lo.

Periódicos metodológicos aventados: *Research Synthesis Methods*, *Systematic Reviews*, *BMC Medical Research Methodology*, *Journal of Clinical Epidemiology*, *BMJ Evidence-Based Medicine* e *Campbell Systematic Reviews*. São candidatos por afinidade temática, não confirmação de elegibilidade, aceitação, fator de impacto ou ausência de custos.

### 15.4. Congresso e publicação posterior

A avaliação cega não oculta fragilidades metodológicas. Relatar o número real de revisores também no resumo, conforme espaço e orientações. Verificar políticas de divulgação prévia, publicação de anais, originalidade e submissão posterior antes de usar o mesmo estudo em congresso e revista. Uma mesma revisão pode originar resumo, artigo e materiais de ciência aberta sem constituir fragmentação indevida, quando permitido.

## 16. Roadmap e marcos decisórios

A sequência abaixo substitui a proposta inicial de aplicação clínica paralela à avaliação do método. Não há cronograma fechado, pois não conhecemos o prazo do congresso nem a duração necessária da avaliação.

| Fase | Atividade | Entregável / condição para avançar |
|---|---|---|
| I. Estado da arte | Investigar revisões individuais, controles, métodos existentes e lacunas. | Mapa crítico da literatura e escopo justificado. |
| II. Desenvolvimento | Construir módulos, SOP, instrumentos, scripts e contingências. | Versão preliminar com decisões documentadas. |
| III. Teste operacional | Simular o fluxo usando dados externos de desenvolvimento. | Funcionamento verificado; falhas corrigidas. |
| IV. Congelamento e registro | Definir versão experimental e protocolo da avaliação. | Manual e plano de avaliação datados; critérios go/no-go predefinidos. |
| V. Avaliação | Aplicar versão congelada em dados reservados. | Estimativas de desempenho, incerteza e limitações. |
| VI. Decisão | Comparar resultados com critérios de progressão. | Aplicação condicionada, reformulação, suspensão ou abandono. |
| VII. Revisão clínica | Avaliar tema, elaborar e registrar protocolo específico, executar e auditar. | Somente se os componentes relevantes tiverem sustentação suficiente e o escopo for compatível. |
| VIII. Divulgação | Submeter estudo metodológico e, quando possível, revisão clínica; depositar materiais. | Produtos científicos e registros associados. |
| IX. Aperfeiçoamento | Investigar generalização, novas versões e componentes. | Novas evidências, versionamento e limites atualizados. |

É possível investigar preliminarmente o tema clínico, as normas do congresso e a viabilidade editorial em paralelo, sem iniciar a execução formal da revisão nem usar seus resultados para ajustar o método. Caso o prazo do congresso não permita a avaliação necessária, será preciso reconsiderar o cronograma, a pergunta ou o delineamento; não reduzir critérios retrospectivamente para atingir o prazo.

## 17. Registro de decisões e questões pendentes

### 17.1. Premissas consolidadas na conversa

- [x] A indisponibilidade de segundo revisor humano é uma restrição real do projeto.
- [x] O objetivo central permanece desenvolver um framework útil para revisões individuais, não apenas descrever suas limitações.
- [x] O benefício metodológico é uma hipótese a testar, não uma conclusão antecipada.
- [x] IA, se utilizada, será ferramenta auxiliar, não segundo revisor humano.
- [x] Transparência e rastreabilidade são necessárias, mas não equivalem à validade.
- [x] Manual geral, protocolo clínico específico e protocolo de avaliação são documentos distintos.
- [x] As decisões essenciais devem ser planejadas antes do registro e da execução formal.
- [x] A recomendação mais recente é condicionar aplicação clínica à avaliação empírica dos componentes pertinentes.
- [x] Não é necessário aguardar aceitação em periódico para considerar uma aplicação já sustentada por evidências.
- [x] O método não deve ser apresentado como equivalente ao padrão Cochrane sem evidência apropriada.
- [x] Alterações justificadas serão documentadas, não ocultadas nem motivadas por resultados desejados.

Os itens acima sintetizam o alinhamento conceitual e as restrições expressas; não representam aprovação formal de cada detalhe operacional.

### 17.2. Questões em aberto — antes de congelar a versão experimental

| Prioridade | Questão | Status |
|---|---|---|
| Alta | Qual a lacuna metodológica efetivamente inédita? | Investigar literatura. |
| Alta | O nome SURE-QC já existe ou é apropriado? | Verificar. |
| Alta | Quais tipos de revisão integram o escopo inicial? | Definir; evitar generalização prematura. |
| Alta | Em quais contextos a abordagem não deve ser utilizada? | Definir critérios de não aplicabilidade. |
| Alta | Quais módulos e controles constituem o mínimo obrigatório? | Fundamentar e testar. |
| Alta | Como separar dados de desenvolvimento e avaliação, evitando vazamento? | Desenhar estudo. |
| Alta | Quais padrões de referência estão disponíveis para triagem, extração e risco de viés? | Avaliar dados, rótulos e licenças. |
| Alta | Quais são desfechos primários, margens, tamanho amostral e critérios go/no-go? | Definir prospectivamente. |
| Alta | Como avaliar viés de ordem, aprendizagem, memória e desenvolvedor? | Definir desenho comparativo. |
| Alta | Quais módulos podem ser avaliados com rigor por apenas um pesquisador? | Avaliar viabilidade e limites. |
| Alta | Quais ferramentas de IA serão testadas, com quais configurações e contingências? | Investigar e documentar. |
| Alta | Como operacionalizar reavaliação e reextração (intervalo, extensão, regras)? | Definir após revisão metodológica. |
| Alta | O PROSPERO aceita a composição real da equipe e o tipo de revisão? | Confirmar regras atuais. |
| Média | Quais funcionalidades atuais de OSF, Figshare e Zenodo atendem ao plano? | Reconfirmar documentação. |
| Média | Como preservar versões, anonimizar dados e cumprir licenças? | Criar procedimentos e testar. |
| Média | Quais ferramentas e custos são compatíveis com a rotina do pesquisador? | Estimar viabilidade. |
| Média | Qual o congresso de 2027 e a data de submissão? | Ainda não informado. |
| Média | Qual o tema clínico e PICO pretendidos? | Tema já existe, mas não foi revelado nesta conversa. |
| Média | Quais são as possibilidades de publicação e consulta editorial? | Mapear após definir o escopo. |

### 17.3. Regras para as próximas discussões

Cada módulo deverá ser trabalhado de forma dialogada: identificar a pergunta metodológica, recuperar a literatura pertinente, comparar alternativas, discutir com o pesquisador, registrar a decisão e sua justificativa, especificar como executar e auditar, estabelecer contingências e indicar o que ainda necessita de avaliação. Nenhuma sugestão do assistente deverá ser incorporada automaticamente ao manual definitivo.

## 18. Referências e recursos para investigação

Esta seção reúne referências e links citados ou discutidos anteriormente, acrescidos de pontos de partida para os módulos. **É uma lista de trabalho, não uma bibliografia sistemática verificada.** Não reproduzir números, títulos, versões, datas, alegações de precedência ou políticas sem conferir fontes primárias e vigência. Algumas publicações foram mencionadas por título ou identificador durante a conversa; confirmar seus metadados e pertinência antes de citar em artigo.

### 18.1. Padrões de condução, relato e avaliação

- Cochrane Handbook for Systematic Reviews of Interventions, [capítulo 4: busca e seleção](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04) e [capítulo 5: extração de dados](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05).
- [PRISMA Statement](https://www.prisma-statement.org/) — PRISMA 2020, PRISMA-P e PRISMA-S.
- [AMSTAR](https://amstar.ca/) — AMSTAR 2 e orientações de aplicação.
- [JBI Manual for Evidence Synthesis](https://jbi-global-wiki.refined.site/) — métodos conforme pergunta e desenho.
- [Risk of Bias tools](https://www.riskofbias.info/) — RoB 2 e ROBINS-I, entre outros recursos.
- [GRADE Working Group](https://www.gradeworkinggroup.org/).
- PRESS, ROBIS, QUADAS e SWiM: localizar publicações e versões aplicáveis durante desenvolvimento dos módulos.
- [ICMJE Recommendations](https://www.icmje.org/recommendations/) — autoria e responsabilidades.
- [CRediT](https://credit.niso.org/) — taxonomia de contribuições.
- [COPE](https://publicationethics.org/) — correções, retratações e integridade editorial.

### 18.2. Triagem individual, métodos abreviados e IA

- Waffenschmidt et al. (2019). Estudo metodológico sobre triagem individual versus dupla. [PubMed: 31253092](https://pubmed.ncbi.nlm.nih.gov/31253092/).
- Gartlehner et al. (2020). Estudo metodológico sobre triagem individual. [PubMed: 31972274](https://pubmed.ncbi.nlm.nih.gov/31972274/).
- *Updated recommendations for the Cochrane rapid review methods guidance for rapid reviews of effectiveness* (2024). [DOI: 10.1136/bmj-2023-076335](https://doi.org/10.1136/bmj-2023-076335).
- *Position Statement on Artificial Intelligence (AI) Use in Evidence Synthesis Across Cochrane, the Campbell Collaboration, JBI, and the Collaboration for Environmental Evidence* (2025). Identificadores PMC diferentes apareceram nas respostas anteriores; localizar e confirmar a versão oficial pelo título antes de citar.
- *Responsible Integration of Artificial Intelligence in Rapid Reviews* (2025). [DOI: 10.1002/cesm.70063](https://doi.org/10.1002/cesm.70063).
- *Detecting false exclusions in single-reviewer literature screening by using AI tools as secondary reviewers: a study protocol for an evaluation study* (mencionado como publicado em 2026). [DOI: 10.1186/s13643-025-03031-7](https://doi.org/10.1186/s13643-025-03031-7). Por se tratar de protocolo, verificar separadamente se há resultados disponíveis; não inferir eficácia.
- Orientações de *Research Synthesis Methods* sobre estudos que avaliam IA generativa em revisões sistemáticas: recuperar a publicação específica, metadados e recomendações antes do desenho da avaliação.
- Whittemore e Knafl (2005). Referencial de revisão integrativa: recuperar e confirmar os dados bibliográficos se necessário para a discussão de delineamentos.

### 18.3. Precedentes editoriais e dados para avaliação

- *Single-Authored Systematic Reviews and Meta-Analyses: A Bibliometric Analysis of Trends and Alignment with Evidence-Based Medicine Guidelines* (mencionado como publicado em 2025). [DOI: 10.2147/JMDH.S545110](https://doi.org/10.2147/JMDH.S545110). Autoria única não comprova seleção por revisor único.
- *Gender Bias in ASD Diagnostic and Screening Tools: A Systematic Review and Meta-Analysis* (mencionado como exemplo de 2026). [DOI: 10.3390/psychiatryint7040145](https://doi.org/10.3390/psychiatryint7040145). Verificar integralmente a seção de métodos e limitações.
- [SYNERGY Dataset](https://github.com/asreview/synergy-dataset) — potencial fonte de referências para testes de triagem; verificar versão, licenças, rótulos e padrões de referência.
- Conjunto adicional de decisões por etapas mencionado em *Research Synthesis Methods*: localizar o artigo e seus dados durante o mapeamento da literatura; referência bibliográfica não foi consolidada na conversa.
- [Center for Open Science — Registered Reports](https://www.cos.io/initiatives/registered-reports).

### 18.4. Plataformas, registros e ferramentas

- [PROSPERO](https://www.crd.york.ac.uk/PROSPERO/) — registro específico, sujeito aos critérios vigentes.
- [OSF Registrations](https://osf.io/registries) — registro e versionamento relacionado.
- [Modelo de pré-registro para revisões sistemáticas e meta-análises](https://doi.org/10.17605/OSF.IO/F8QD5) — confirmar a adequação ao documento a registrar.
- [OSF Projects Transition](https://help.osf.io/article/727-osf-projects-transition) e [OSF Changes](https://www.cos.io/osf-changes) — verificar datas, funcionalidades e regras de migração.
- [Figshare](https://figshare.com/) e [Zenodo](https://zenodo.org/) — depósito, compartilhamento, licenças, anonimato e versões.
- [GitHub](https://github.com/) — opção operacional para versionamento privado; Git local também é possível.
- [Rayyan](https://www.rayyan.ai/), [Zotero](https://www.zotero.org/), [ASReview](https://asreview.nl/) e [metafor](https://www.metafor-project.org/) — ferramentas candidatas.

## 19. Próxima etapa

O trabalho imediato não é registrar o SURE-QC, criar todos os repositórios ou iniciar a revisão clínica. É iniciar o **Módulo 01 — Fundamentação, objetivos, escopo e aplicabilidade**, com mapeamento crítico do estado da arte.

As primeiras entregas deverão ser uma definição operacional do problema, uma delimitação de escopo factível, um levantamento dos métodos existentes e uma avaliação de quais lacunas justificam o framework. A partir disso, poderão ser estabelecidos os requisitos de cada módulo, com um registro cumulativo de decisões.

Este memorial pode servir de documento-base para retomar as discussões, sem perder o histórico das reformulações. Não deverá ser depositado como protocolo final ou citado como demonstração de eficácia.

> **Princípio norteador:** desenvolver uma solução metodológica para pesquisadores que conduzem revisões sistemáticas individualmente, sem pressupor que a solução funciona. Investigar empiricamente seu benefício e seus limites, documentar as decisões e aplicar apenas os componentes sustentados pelas evidências pertinentes. A missão original permanece; a avaliação científica é o caminho para determinar até onde ela pode ser alcançada.

---

**Fim do memorial — versão 0.1.**
