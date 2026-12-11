# SURE-QC — Log cumulativo de decisões

**Finalidade:** registrar, com data, cada decisão metodológica ou de planejamento, sua justificativa e o momento em relação aos dados. O log poderá ser apresentado a pareceristas como trilha de auditoria do desenvolvimento do framework.

**Fuso horário de referência:** horário de Brasília (BRT, UTC−3).

**Regras do log**
1. As entradas são apenas acrescentadas e nunca reescritas. Uma decisão revista ganha uma entrada nova que remete à anterior (campo "Substitui").
2. Cada entrada informa se já havia dados, rótulos de referência ou resultados conhecidos no momento da decisão.
3. Contribuições do assistente de IA são identificadas como sugestões. A decisão é sempre do pesquisador.
4. **Prova de data:** este arquivo, sozinho, pode ser editado. Nos marcos (fim do Módulo 01, congelamento da v1.0, antes da avaliação), uma cópia deve ser registrada com carimbo de tempo de terceiros, como OSF Registrations ou Zenodo. Os identificadores desses registros devem ser anotados aqui.

**Legenda de status:** ✅ decidido · 🔄 provisório · ⏳ pendente · ❌ descartado

---

## Antecedentes (antes deste log)

| ID | Data | Decisão | Fonte |
|---|---|---|---|
| D-000 | até 2026-12-10 | Premissas, arquitetura e plano descritos no Memorial v0.1, seções 1 a 19 e 17.1 | `Memorial_v0.1.md` (discussão anterior com outro assistente de IA) |

---

## Entradas

### D-001 — 2026-12-10 — Verificação de referências-chave do memorial
- **Status:** ✅
- **Decisão:** as referências abaixo foram conferidas no PubMed e podem ser citadas, depois da leitura do texto completo.
  - Waffenschmidt et al., 2019, *BMC Med Res Methodol* — doi:10.1186/s12874-019-0782-0
  - Gartlehner et al., 2020, *J Clin Epidemiol* — doi:10.1016/j.jclinepi.2020.01.005
  - Affengruber, Kleijnen & Gartlehner, 2026, *Syst Rev* (protocolo) — doi:10.1186/s13643-025-03031-7
  - Gartlehner et al., 2025, *Cochrane Evid Synth Methods* (posição do Rapid Reviews Methods Group) — doi:10.1002/cesm.70063
  - Declaração conjunta Cochrane/Campbell/JBI/CEE 2025, copublicada — doi:10.1002/cl2.70074 e doi:10.1186/s13750-025-00374-5
  - Shamsi et al., 2025, *J Multidiscip Healthc* (bibliométrico) — doi:10.2147/JMDH.S545110
- **Ressalvas registradas:**
  - Os valores de 3% e 13% de Waffenschmidt (revisores experientes versus menos experientes) e de Gartlehner (triagem dupla versus única) vêm de comparações diferentes. Não podem ser misturados.
  - O artigo bibliométrico critica revisões com autor único. Deve ser citado como motivação do problema, nunca como precedente favorável.
- **Ainda não verificadas:** diretriz de revisões rápidas do BMJ 2024 (doi:10.1136/bmj-2023-076335), números do SYNERGY, datas de transição do OSF e exemplo da *Psychiatry Int*.
- **Dados conhecidos no momento:** nenhum.

### D-002 — 2026-12-10 — Identificação do concorrente metodológico mais próximo
- **Status:** ✅
- **Decisão:** o protocolo Affengruber et al. (2026) passa a ser leitura obrigatória e comparador de referência para o módulo de triagem. Ele avalia ferramentas clássicas de aprendizado de máquina (ASReview, DAISY, EPPI-Reviewer e Rayyan) como verificadores secundários na triagem por revisor único.
- **Consequência:** sozinha, a pergunta "a IA detecta falsas exclusões na triagem individual?" não é inédita. A lacuna candidata do SURE-QC passa a ser:
  1. uso de LLMs;
  2. cobertura do fluxo completo (extração, risco de viés e impacto na meta-análise);
  3. combinação de componentes, com custo medido.
- **Pendência:** a lacuna será confirmada pelo mapeamento do Módulo 01.

### D-003 — 2026-12-10 — Correções de sugestões anteriores do assistente
- **Status:** ✅
- **Decisão:**
  1. A "microcolaboração de auditoria", que pressupõe um segundo humano, sai dos requisitos. No máximo, pode entrar como componente opcional.
  2. A IA será descrita como "verificação automatizada" ou "ferramenta de verificação secundária", nunca como segundo revisor humano.
- **Justificativa:** manter a coerência com a restrição de pessoal (Memorial, seção 1.2) e com a premissa de integridade (seção 17.1).

### D-004 — 2026-12-10 — Abandono do objetivo do congresso de 2027
- **Status:** ✅ (decisão do pesquisador)
- **Substitui:** Memorial, seção 1.3 (item 1), e as seções 15.4 e 16 (linha clínica vinculada ao congresso).
- **Decisão:** o projeto se concentra exclusivamente na produção metodológica do SURE-QC. A revisão clínica fica adiada, sem prazo, e continua condicionada aos critérios de seguir ou parar.
- **Justificativa:** eliminar o conflito entre o prazo do congresso e a regra de avaliar o método antes de aplicá-lo, evitando a pressão para afrouxar critérios.

### D-005 — 2026-12-10 — Cronograma e marco de apresentação
- **Status:** ✅ (decisão do pesquisador)
- **Decisão:** a janela de trabalho intensivo vai de 2026-12-10 a 2027-01-31, período de férias. Os resultados serão apresentados aos professores depois do retorno às aulas (2027-02-01), para avaliação crítica e contribuições. A submissão a periódico virá depois, ao longo de 2027.
- **Implicação registrada:** se algum professor fizer contribuição intelectual substancial, a autoria será avaliada pelos critérios do ICMJE (Memorial, seção 14.1). Correção de forma não gera autoria.

### D-006 — 2026-12-10 — Recurso de IA disponível
- **Status:** ✅ (informação do pesquisador)
- **Decisão:** o recurso de IA disponível é a **API da OpenAI (ChatGPT)**, com assinatura paga. Os experimentos com LLM usarão modelos da OpenAI acessados pela API.
- **Implicações:**
  1. Princípio de independência tecnológica (Memorial, seção 6.3): o framework especificará requisitos de desempenho por tarefa, não uma marca. Os resultados valerão apenas para os modelos e versões testados.
  2. A API permite registrar modelo, versão datada, parâmetros (temperatura, seed quando disponível), prompts e saídas brutas. Isso é necessário para a reprodutibilidade (Memorial, seção 8.2).
  3. Ferramentas de ML clássico gratuitas, como o ASReview, continuam disponíveis como comparadores, sem custo.
  4. Os custos de API devem ser estimados antes de cada experimento e registrados.

### D-007 — 2026-12-10 — Escopo do primeiro ciclo (versão mínima viável)
- **Status:** 🔄 (sugestão do assistente, aguardando confirmação do pesquisador)
- **Proposta:** em vez de desenvolver os 20 módulos antes de qualquer teste, o primeiro ciclo avalia um único módulo, a **triagem de títulos e resumos**. Motivos: há padrão de referência disponível (SYNERGY) e há um comparador publicado (Affengruber et al.).
- **Ordem proposta para os módulos seguintes:** extração de dados (referência: dados de revisões Cochrane), depois risco de viés.
- **Medida candidata contra contaminação:** reservar para o conjunto de teste as revisões publicadas depois da data de corte de treinamento dos modelos avaliados.
- **Braço candidato:** LLM sem humano, para separar o efeito do framework do efeito do avaliador-desenvolvedor.

### D-008 — 2026-12-10 — Início do Módulo 01 (mapeamento do estado da arte)
- **Status:** 🔄 em andamento
- **Decisão:** fazer um mapeamento estruturado no PubMed, organizado em uma matriz de lacunas (etapa × tipo de ferramenta × cenário × métricas). Embase e Scopus ficam a cargo do pesquisador, porque o assistente não tem acesso a elas.
- **Natureza:** mapeamento exploratório para definir o escopo. Não é uma revisão de escopo formal. Uma revisão de escopo publicável exigiria protocolo próprio.
- **Arquivo:** `01_State_of_the_Art/Mapeamento_Modulo01_v0.1.md`

### D-009 — 2026-12-10 — Resultado preliminar do mapeamento (Módulo 01, v0.1)
- **Status:** 🔄 provisório (só PubMed; textos completos ainda não lidos)
- **Achado:** nenhum estudo localizado avalia, em qualquer etapa, um único revisor humano + LLM como verificador mascarado e comparado a uma referência externa. Também não foi localizada avaliação do impacto desses erros na meta-análise final.
- **Novos estudos-chave identificados:** Gartlehner 2025 (*Ann Intern Med*, extração assistida por LLM), Fleurence 2026 (ISPOR, boas práticas), Nyrhi 2026 (*EBioMedicine*, LLMs em risco de viés), Dogra 2025 (viés de autoridade), Kataoka 2026 (*RSM*, extração autônoma) e Shen 2025 (framework conceitual concorrente, sem validação).
- **Regras candidatas R1 a R7** derivadas da literatura: ver `Mapeamento_Modulo01_v0.1.md`, seção 4. Ainda não foram adotadas.
- **Consequência para D-007:** reforça a triagem como primeiro módulo e o risco de viés como último. A IA no risco de viés só sinaliza.
- **Dados conhecidos no momento:** nenhum dado experimental; apenas a literatura publicada.

### D-010 — 2026-12-10 — Confirmação do D-007
- **Status:** ✅ (decisão do pesquisador)
- **Decisão:** o primeiro ciclo avalia apenas o módulo de triagem de títulos e resumos. Extração e risco de viés ficam para depois da apresentação aos professores.
- **Observação:** o posicionamento desse módulo pode mudar em função do D-012.

### D-011 — 2026-12-10 — Fontes bibliográficas sem acesso institucional
- **Status:** ✅
- **Contexto:** o pesquisador não tem acesso a Embase, Scopus ou Web of Science.
- **Decisão:** o mapeamento usa fontes gratuitas: **PubMed** (pela ferramenta do assistente), **OpenAlex** (API) e **Europe PMC** (API). O ambiente do assistente foi configurado para acessar api.openalex.org e www.ebi.ac.uk.
- **Implicações:**
  1. Limitação a relatar: sem Embase, a cobertura de anais e da literatura europeia é menor. O OpenAlex compensa em parte, pois inclui preprints e anais de computação, relevantes para estudos de LLM.
  2. **Candidato a componente do framework (Módulo 05):** uma estratégia de busca viável sem acesso institucional (PubMed + OpenAlex + Europe PMC + registros de ensaios + busca de citações). A restrição de recursos não se limita a pessoal.
  3. O estudo de avaliação (triagem no SYNERGY) não depende de bases de assinatura.
- **Arquivos:** os scripts e as saídas brutas das buscas no OpenAlex estão em `02_Search_Strategies/OpenAlex_2026-12-10/`.

### D-012 — 2026-12-10 — Correção do D-009: a lacuna estava superestimada
- **Status:** ✅ (correção) / ⏳ (novo posicionamento pendente)
- **Substitui:** a afirmação de lacuna do D-009.
- **Fato:** o OpenAlex localizou estudos que avaliam diretamente um revisor humano + LLM como segundo revisor: Devane et al. 2026 (Zenodo, 26/11/2026), Fontelo 2026 (preprint, mesma motivação das revisões com autor único), Andersen et al. 2025 (*CESM*, extração) e um registro no OSF sobre a propagação de erros de extração para meta-análises Cochrane. A revisão viva do AHRQ (2026) já reúne 168 estudos.
- **Lição metodológica registrada:** o PubMed sozinho foi insuficiente para este tema. Estudos de IA aparecem primeiro em preprints e repositórios. Essa lição sustenta o D-011.
- **Lacuna remanescente candidata:** um protocolo operacional integrado para revisor único, com regras por etapa graduadas pela maturidade da evidência, registro e relato padronizados, critérios de não aplicabilidade, um **procedimento de qualificação local do LLM** independente de modelo, e avaliação empírica em pelo menos uma etapa.
- **Pendências:** ler os textos completos de Devane 2026 e Fontelo 2026 antes de congelar o posicionamento; o pesquisador decide o novo enquadramento.
- **Nome:** a busca por "SURE-QC" no OpenAlex retornou 0 resultados.

### D-013 — 2026-12-10 — Posicionamento definitivo do produto (corrige o enquadramento do D-012)
- **Status:** ✅ (decisão do pesquisador)
- **Substitui:** a classificação de "sobreposição alta" atribuída a Devane 2026, Fontelo 2026 e Andersen 2025 no `Mapeamento_Modulo01_v0.2_OpenAlex.md` (o arquivo fica preservado; a classificação perde a validade).
- **Decisão:** o SURE-QC é um **framework e protocolo operacional de condução** para que pesquisadores independentes, sem equipe, conduzam revisões sistemáticas sozinhos, mantendo ou se aproximando do rigor da condução em dupla preconizada pela Cochrane (Handbook/MECIR) e relatada conforme o PRISMA.
- **Distinção de natureza dos trabalhos:**
  - **Estudos comparativos** (por exemplo, o SWAR de Devane 2026, que compara três abordagens de triagem: um revisor + LLM; dois revisores; um revisor + verificação de 20% por um segundo revisor) **produzem evidência sobre componentes**.
  - O **SURE-QC integra essa evidência num protocolo** que cobre todas as etapas, define regras, contingências e critérios de não aplicabilidade.
  - Esses estudos são a **base de evidência** do framework, não concorrentes.
- **Consequência:** a pergunta de originalidade deixa de ser "alguém já testou IA como segundo revisor?" e passa a ser "existe um protocolo operacional integrado para a condução individual?". Até o momento, nenhum foi localizado. A verificação continua no Módulo 01.

### D-014 — 2026-12-10 — Funções da revisão em dupla que o framework deve substituir
- **Status:** ✅ (decisão do pesquisador)
- **Decisão:** a revisão em dupla independente é decomposta em três funções metodológicas. Cada mecanismo do SURE-QC será justificado pela função que substitui.
  - **F1. Detecção de erros aleatórios:** lapsos, fadiga, erros de transcrição, exclusões inadvertidas.
  - **F2. Correção de julgamentos idiossincráticos:** viés sistemático de interpretação de um único avaliador.
  - **F3. Calibração dos critérios:** aplicação consistente de critérios ambíguos ao longo do tempo.
- **Instrumento:** matriz de equivalência funcional por etapa, com as colunas exigência Cochrane/MECIR × funções × mecanismo SURE-QC × evidência × maturidade × risco residual.
- **Consideração não metodológica (sugestão do assistente, a confirmar):** a "legitimidade editorial" (a expectativa de pareceristas de ver dois revisores) não é tratada como função metodológica. Será abordada pela transparência e pelo relato (Módulo 19) e pela consulta editorial prévia.

### D-015 — 2026-12-10 — Meta de rigor: aproximação com distância medida
- **Status:** ✅ (decisão do pesquisador)
- **Decisão:** o SURE-QC busca **aproximar-se** do rigor da condução em dupla, **medindo a distância remanescente**. Não alega equivalência.
- **Implicações para a avaliação:**
  1. Hipótese principal: a condução individual com SURE-QC é superior à condução individual sem os controles adicionais.
  2. Estimativa descritiva, com intervalo de confiança, da distância até a referência em dupla. Não haverá teste de equivalência nem de não inferioridade nesta versão.
  3. Equivalência fica como meta possível de versões futuras, com amostra e margem pré-especificadas.
- **Consequência para o relato:** os manuscritos não usarão termos como "equivalente", "substitui" ou "mesmo rigor que", e sim "aproxima-se" com a distância estimada.

### D-016 — 2026-12-10 — Verificação das normas Cochrane e matriz de equivalência funcional v0.1
- **Status:** ✅ (verificação) / ⏳ (decisão sobre o primeiro módulo validado)
- **Verificado no texto da Cochrane** (cópias em `01_State_of_the_Art/Sources/Cochrane_2026-12-10/`):
  - Triagem de títulos e resumos em dupla: *"desirable, but not mandatory"* (C39). Handbook, cap. 4: revisor único é *"acceptable"*.
  - Obrigatórios em dupla: C39 (elegibilidade final), C46 (dados de desfecho) e C53 (risco de viés). Altamente desejável: C45 (características dos estudos).
  - A justificativa literal da MECIR para a duplicidade (*"risk of making mistakes"* e *"influenced by a single person's biases"*) corresponde a F1 e F2. A pilotagem do Handbook corresponde a F3. Isso dá fundamento normativo ao D-014.
  - O Handbook, cap. 4, cita *"single human screening in combination with machine learning approaches"* como direção promissora.
- **Produto:** `01_State_of_the_Art/Matriz_Equivalencia_Funcional_v0.1.md`, com os mecanismos S1 a S9 do módulo de seleção, um esboço dos módulos de extração e risco de viés e a operacionalização da distância (desenho pareado H × H+S × R).
- **Decisão pendente (revisão do D-010):** como a triagem com revisor único já é aceita pela Cochrane, o assistente recomenda validar primeiro a **extração de dados de desfecho (C46)**. Aguarda decisão do pesquisador.
- **Também verificado:** a diretriz de revisões rápidas BMJ 2024 (doi:10.1136/bmj-2023-076335) existe (Garritty et al., Cochrane Rapid Reviews Methods Group). O conteúdo das recomendações ainda não foi lido.

### D-017 — 2026-12-10 — Primeiro módulo a ser validado: extração de dados de desfecho
- **Status:** ✅ (decisão do pesquisador)
- **Substitui:** a escolha do módulo em D-007 e D-010 (triagem de títulos e resumos).
- **Decisão:** o primeiro teste empírico (até 2027-01-31) avalia o módulo de **extração de dados de desfecho** (MECIR C46, dupla obrigatória).
- **Ordem prevista para os ciclos seguintes (2027):**
  1. Extração de dados de desfecho (C46) — 1º ciclo
  2. Seleção dos estudos: triagem + elegibilidade no texto completo (C39) — 2º ciclo
  3. Risco de viés (C53) — 3º ciclo
- **Etapas sem teste empírico próprio nesta fase:** busca, gerenciamento bibliográfico, registro, síntese estatística reproduzível por scripts e relato. Elas serão fundamentadas em recomendações existentes (maturidade RE) e documentadas no manual.
- **Justificativa:** a Cochrane já aceita triagem de títulos e resumos com revisor único (C39, nota; Handbook cap. 4). A extração de dados de desfecho é obrigatória em dupla e alimenta diretamente a meta-análise, o que permite medir a distância na estimativa combinada (Matriz v0.1, seção 5).
- **Implicação de mascaramento (a partir desta data):** o pesquisador não deve consultar os resultados (tabelas de dados, forest plots, análises) das revisões Cochrane que venham a servir de referência até concluir a própria extração.

### D-018 — 2026-12-10 — Âncora do objetivo principal (Carta do Projeto)
- **Status:** ✅ (decisão do pesquisador)
- **Decisão:** o objetivo principal fica fixado nas palavras do pesquisador:
  > "Eu não quero fazer mais um estudo sobre IA versus humano. Eu quero desenvolver e avaliar um protocolo que permita a um pesquisador sem equipe conduzir uma revisão sistemática inteira sozinho, aproximando-se do rigor da condução em dupla, e medir o quanto ele se aproxima."
- **Documento-âncora:** `00_Administration/Carta_do_Projeto.md`, com o que o SURE-QC é e não é, a relação com a literatura, a lógica da avaliação e as perguntas de controle aplicáveis a toda proposta.
- **Contexto:** o pesquisador percebeu um desvio de rumo. As buscas e sugestões recentes do assistente estavam centradas em "LLM como segundo revisor", o que aproximava o projeto de um estudo de IA contra humano. A IA volta a ser tratada como um componente entre vários (coerente com o Memorial, seções 4.7 e 17.1).

### D-019 — 2026-12-10 — Desenho de avaliação em camadas (módulo de extração de dados de desfecho)
- **Status:** ✅ (decisão do pesquisador; os detalhes operacionais serão especificados no protocolo de avaliação)
- **Desenho sequencial pareado:** a mesma passagem de trabalho humano gera estados versionados do conjunto de dados.
  - **Camada 0 (H0):** extração individual convencional, com formulário pilotado (C43) e anotação da origem de cada número (página, tabela ou figura).
  - **Camada 1 (H1, mecanismos sem IA):** checagens computacionais de plausibilidade + reextração mascarada dos dados críticos depois de um intervalo, em ordem embaralhada + reconciliação na fonte.
  - **Camada 2 (H2, verificação por LLM):** extração independente pelo LLM, sem acesso aos dados humanos. A saída só é mostrada ao pesquisador **depois** do fechamento da Camada 1. Segue-se a comparação automática e a reconciliação na fonte com citação obrigatória.
  - **Referência (R):** dados das revisões Cochrane, extraídos em dupla. O pesquisador permanece mascarado até o fechamento da Camada 2.
- **Resultados previstos:** (a) distância de cada camada em relação a R (erros por item, por tipo e por gravidade; diferença na estimativa combinada e no IC das meta-análises refeitas; mudança de conclusão); (b) incremento de cada camada; (c) **atribuição de cada correção ao mecanismo que a detectou**; (d) tempo e custo por camada.
- **Limitações já identificadas:**
  - Mecanismos que atuam durante a primeira passagem (formulário, anotação da origem) não podem ser isolados no desenho sequencial e ficam declarados como parte da condução convencional.
  - O efeito de ordem é inevitável: a Camada 2 sempre vem depois da 1.
  - R também contém erros. Discrepâncias serão adjudicadas na fonte, sempre que possível sem identificação da camada de origem.
- **Consequência:** a Matriz de Equivalência Funcional precisa de uma v0.2, que reordene os mecanismos (os sem IA primeiro) e detalhe o módulo de extração conforme este desenho.

### D-020 — 2026-12-10 — Base de evidência do módulo de extração inclui a literatura sem IA
- **Status:** ✅
- **Estudos verificados no PubMed:**
  - Buscemi et al., 2006, *J Clin Epidemiol* — doi:10.1016/j.jclinepi.2005.11.010: a extração individual gerou 21,7% mais erros do que a dupla. Na maioria dos desfechos, não houve diferença substancial nas estimativas de efeito. A extração individual levou 36,1% menos tempo.
  - Mathes et al., 2017, *BMC Med Res Methodol* — doi:10.1186/s12874-017-0431-4: taxas de erro de extração de até 50%; os erros frequentemente afetam as estimativas; a evidência sobre métodos de extração é fraca.
  - Gøtzsche et al., 2007, *JAMA* — doi:10.1001/jama.298.4.430: 63% das meta-análises com diferença de médias padronizada tinham erro em pelo menos um ensaio. Erros comuns: número de pacientes, médias, desvios-padrão e **sinal do efeito**. Em 2 de 10 meta-análises, a significância apareceu ou desapareceu.
- **Uso:**
  1. Os tipos de erro descritos por Gøtzsche (N, média, desvio-padrão, sinal) definem as checagens de plausibilidade da Camada 1.
  2. Buscemi e Mathes oferecem a estimativa de base da distância entre extração individual e dupla.

### D-021 — 2026-12-10 — Divisão de papéis para o mascaramento
- **Status:** ✅ (decisão do pesquisador)
- **Decisão:**
  - **Assistente (gestor de dados, sem papel de revisor):** aplica os critérios de seleção das revisões Cochrane de referência, identifica os ensaios de acesso aberto, monta e guarda o conjunto de referência (R) e entrega ao pesquisador apenas fichas sem números (pergunta, desfechos, tempos de seguimento, lista de ensaios e acesso aos textos).
  - **Pesquisador:** executa as Camadas 0 a 2 sem acesso a R. O pesquisador só vê R depois de fechar e versionar a Camada 2.
- **Salvaguardas:** os critérios de seleção são definidos e registrados **antes** de se ver qualquer candidato. A seleção entre os candidatos elegíveis é aleatória, com semente registrada. R fica num arquivo separado, com hash registrado no log no momento da criação.
- **Limitação a declarar:** a preparação de R por um assistente de IA pode introduzir erros de transcrição na referência. Por isso, as discrepâncias entre a extração do pesquisador e R serão adjudicadas na fonte, nunca presumindo que R esteja correta.

### D-022 — 2026-12-10 — Escopo por tipo de dado: manual modular × validação por etapas
- **Status:** 🔄 (proposta do assistente em resposta à questão do pesquisador; aguarda confirmação)
- **Questão do pesquisador:** se a validação cobre só desfechos dicotômicos e contínuos, o protocolo fica frágil para revisões com outros tipos de desfecho?
- **Proposta:**
  1. **Separar o escopo do manual do escopo da validação.** O manual cobre todos os tipos de dado; cada validação declara o que testou.
  2. **Mecanismos gerais** (anotação da origem, segunda extração independente, reconciliação na fonte, registro) valem para qualquer tipo de dado.
  3. **Submódulos por tipo de dado**, com checagens de plausibilidade específicas: dicotômico; contínuo; tempo até o evento (HR, log-rank, curvas de Kaplan-Meier); estimativas ajustadas com IC (variância inversa genérica); contagens e taxas; ordinais; outros. Cada submódulo traz sua maturidade (RE, AS ou PE).
  4. **Relato de aplicabilidade:** "validado para dicotômicos e contínuos; para os demais tipos, mecanismos aplicáveis por analogia (PE), ainda não validados". O mesmo princípio vale para tipos de revisão (escopo inicial = revisões de intervenção; Memorial, seção 17.2).
  5. Os outros tipos de dado entram nos ciclos de validação seguintes, por ordem de frequência em revisões de intervenção (próximo candidato: estimativas ajustadas e tempo até o evento).
- **Princípio:** a fragilidade não está em validar por partes, mas em **alegar** mais do que foi validado (Memorial, seção 6.3, "escopo explícito").

### D-023 — 2026-12-10 — Exclusão de temas familiares e checagem de familiaridade
- **Status:** ✅ (decisão do pesquisador)
- **Decisão:** excluir do conjunto de referência qualquer revisão sobre **transtorno do espectro autista (TEA)**: população-alvo com TEA, intervenções dirigidas ao TEA, ou transtornos do neurodesenvolvimento com participantes com TEA. O TCC do pesquisador é uma revisão sistemática com meta-análise sobre TEA, com dois anos de estudo do tema. A orbitopatia de Graves continua excluída.
- **Salvaguarda adicional (proposta do assistente, incorporada aos critérios v0.2):** antes da extração, o pesquisador vê apenas os títulos dos ensaios e marca os que já tenha lido. Os marcados são substituídos ou excluídos, com registro.
- **Arquivo:** `03_Evaluation_Extraction/Criterios_Selecao_Referencia_v0.2.md` (a v0.1 fica preservada).

### D-024 — 2026-12-10 — Modelos disponíveis na API da OpenAI
- **Status:** ⏳ pendente
- **Informação do pesquisador:** a conta dá acesso a GPT-6.2 ASTRA, GPT-6.2 SOL, GPT-6.1 TERRA e GPT-6 LUNA.
- **Pendências:** o assistente não conhece esses modelos. Para cada um, consultar na documentação oficial da OpenAI: (a) a data de corte de conhecimento; (b) se aceita arquivo PDF ou imagem como entrada; (c) se existe identificador com data fixa (snapshot); (d) o custo por milhão de tokens.
- **Regra de escolha (a registrar antes de qualquer teste):** o modelo é escolhido por critérios documentados (capacidade de ler o documento, snapshot fixo, custo compatível), nunca pelo desempenho no conjunto de avaliação. Se houver comparação entre modelos, ela será feita só no conjunto de desenvolvimento, com regra de decisão pré-especificada.

### D-025 — 2026-12-10 — Características dos modelos da OpenAI (capturas da documentação)
- **Status:** 🔄 (informação registrada; escolha do modelo pendente)
- **Fonte:** capturas de tela da documentação da OpenAI enviadas pelo pesquisador, guardadas em `00_Administration/Registros_Externos/OpenAI_modelos_2026-12-10/`.

| Modelo (ID) | Preço por 1M tokens (entrada/saída) | Entrada | Data de corte | Observação da documentação |
|---|---|---|---|---|
| GPT-6 Astra (`gpt-6-astra`) | US$ 10 / 50 | Texto, imagem | 2026-04-30 | Raciocínio complexo |
| GPT-6.1 Sol (`gpt-6.1-sol`) | US$ 2 / 10 | Texto, imagem | 2026-04-30 | "Desempenho próximo ao do Astra em tarefas complexas, por um custo menor" |
| GPT-6 Sol (`gpt-6-sol`) | US$ 2 / 10 | Texto, imagem | 2026-04-20 | A documentação indica o 6.1 Sol como mais recente |
| GPT-5.6 Sol (`gpt-5.6-sol`) | US$ 5 / 30 | Texto, imagem | 2026-02-16 | Principal da família 5.6 |
| GPT-5.6 Terra (`gpt-5.6-terra`) | US$ 2 / 12 | Texto, imagem | 2026-02-16 | Categoria "mini" |
| GPT-5.6 Luna (`gpt-5.6-luna`) | US$ 0,2 / 1,2 | Texto, imagem | 2026-02-16 | Categoria "nano" |

Todos têm janela de contexto de cerca de 1,05M tokens, saída de até 128k tokens e o parâmetro `reasoning.effort`.

- **Discrepância a resolver:** os nomes informados antes pelo pesquisador (GPT-6.2 ASTRA, GPT-6.2 SOL, GPT-6.1 TERRA, GPT-6 LUNA) não coincidem com os das capturas. É preciso confirmar quais modelos aparecem de fato na conta (Playground ou lista de modelos da API).
- **Não confirmado nas capturas:** (a) entrada de arquivo PDF (só "texto, imagem" aparece); (b) existência de snapshot datado (só aparecem aliases).
- **Proposta do assistente (aguarda decisão):** modelo primário **GPT-6.1 Sol**.
  - Data de corte mais recente (empatada com o Astra), o que mantém a mesma janela para o E1.
  - Custo um quinto do Astra.
  - **Representa melhor o usuário-alvo do SURE-QC**, pesquisadores com poucos recursos (Carta do Projeto, seção 2).
  - `reasoning.effort` fixado antes do teste.
  - Registrar o identificador de modelo que a API devolve em cada chamada.
  - Executar todas as chamadas do conjunto de avaliação numa janela curta de tempo.
- **Entrada dos artigos (proposta):** texto completo estruturado (XML do PMC, que preserva as tabelas) mais imagens das páginas com figuras ou tabelas, já que a entrada de PDF não está confirmada. O pesquisador lê o mesmo artigo em PDF. A diferença de formato será registrada como característica do mecanismo.

### D-026 — 2026-12-11 — Ausência de snapshot datado e medidas de reprodutibilidade do componente de IA
- **Status:** 🔄 (fato registrado; medidas propostas aguardam confirmação junto com a escolha do modelo, D-025)
- **Fonte:** seis capturas da seção "Snapshots" da documentação da OpenAI, enviadas pelo pesquisador em 2026-12-11 e guardadas em `00_Administration/Registros_Externos/OpenAI_snapshots_2026-12-11/`, com hashes em `SHA256SUMS.txt`.
- **Fato:** cada modelo lista **um único snapshot, idêntico ao alias**: `gpt-6-astra`, `gpt-6-sol`, `gpt-6.1-sol`, `gpt-5.6-sol`, `gpt-5.6-terra` e `gpt-5.6-luna`. Não existe versão com data fixa. O fornecedor pode, portanto, alterar o modelo servido sob o mesmo nome sem aviso.
- **Outras informações das capturas:**
  - Os modelos também são oferecidos pelo Amazon Bedrock (`openai.<id>`). O Astra e o 6.1 Sol estão em *private preview* no Google Cloud. Esses provedores não serão usados.
  - Limites de taxa: o nível Free não tem suporte. O nível Build permite 5.000 requisições e 1M de tokens por minuto (Luna: 2M), muito acima do volume do estudo.
  - Na página do 6.1 Sol não aparece a coluna "limite da fila de lotes" (Batch), que aparece nos outros modelos. Não foi confirmado se o processamento em lote existe para esse modelo, e o estudo não depende dele.
- **Consequência para o E1 (critérios v0.2):** a data de corte mais recente entre os seis modelos é 2026-04-30. Exigir revisões Cochrane publicadas **depois de 2026-04-30** torna o E1 válido para qualquer um deles, de modo que a escolha entre eles não bloqueia a seleção das revisões. Ressalva: se a conta tiver modelos não documentados nestas capturas (D-024), a data de corte deles precisa ser verificada.
- **Medidas propostas (a incorporar ao SOP e ao protocolo registrado):**
  1. Guardar, para cada chamada, a requisição e a resposta brutas (JSON), com data, hora e hash SHA-256, incluindo o identificador de modelo e qualquer marcador de versão que a API devolva.
  2. Congelar o prompt, o `reasoning.effort` e os demais parâmetros antes do conjunto de avaliação.
  3. Executar todas as chamadas da Camada 2 do conjunto de avaliação numa janela curta de tempo (meta: até 48 h).
  4. **Teste-sentinela:** um pequeno conjunto fixo de extrações da revisão de desenvolvimento, executado no início e no fim da janela. Se as respostas mudarem além da variação esperada entre execuções, registrar e avaliar antes de analisar.
  5. **Variação entre execuções (só no desenvolvimento):** executar a Camada 2 duas vezes sobre a revisão de desenvolvimento para estimar a concordância do modelo consigo mesmo. O resultado orienta o SOP (por exemplo, se uma execução basta) e não toca o conjunto de avaliação.
  6. **Limitação a declarar:** terceiros poderão reproduzir o protocolo, mas não necessariamente as saídas exatas do modelo. O registro integral das saídas (S9) permite auditar o que foi feito.
- **Coerência com a Carta do Projeto:** as medidas protegem a avaliação da camada de IA (H2). As camadas H0 e H1 não dependem de nenhum modelo.

### D-027 — 2026-12-11 — Aprovações: modelo, escopo por tipo de dado e critérios de seleção congelados
- **Status:** ✅ (decisões do pesquisador)
- **Respostas do pesquisador (2026-12-11):**
  1. "Confirmo": modelo principal **GPT-6.1 Sol** (`gpt-6.1-sol`), data de corte 2026-04-30. O D-024 e o D-025 ficam resolvidos. Os nomes "6.2" informados antes não aparecem na documentação capturada e não serão usados.
  2. "Sim": o **D-022 fica confirmado** (o manual cobre todos os tipos de dado; a validação declara que testou só dicotômicos e contínuos).
  3. "Sim": os **critérios de seleção v0.2 ficam aprovados**, com o E1 fixado em publicações a partir de 2026-05-01.
- **Congelamento:** `03_Evaluation_Extraction/Criterios_Selecao_Referencia_v1.0_CONGELADO.md` (somente leitura), com SHA-256 `9fb4965d51427eb0b41b123f2c91e4b5a81ba13f45f2ec353381ff7083eda3e7`. O conteúdo é o da v0.2. Foram acrescentados só a data do E1, a regra da semente e o registro da aprovação.
- **Regra da semente (fixada antes da busca):** a lista de PMIDs é ordenada numericamente e embaralhada com `random.Random(semente).shuffle()` (Python 3), com semente = `int("9fb4965d", 16)` = **2679412317**, os 8 primeiros caracteres hexadecimais do hash do documento congelado. A semente deriva de um documento fixado antes de qualquer candidato ser visto e, portanto, não pôde ser escolhida em função dos resultados.
- **Medidas do D-026** (registro bruto, prompt congelado, janela curta, teste-sentinela, variação entre execuções no desenvolvimento): apresentadas ao pesquisador em 2026-12-11, sem objeção. Serão incorporadas ao SOP.
- **Análise de sensibilidade pré-especificada (proposta do assistente, sem mudança nos critérios):** no caso de revisões *atualizadas*, um ensaio que já constava de uma versão anterior publicada antes de 2026-04-30 pode ter tido seus dados vistos pelo modelo no treinamento. Cada ensaio será marcado como "presente em versão pré-corte: sim/não", e o desempenho da Camada 2 será relatado também separadamente por essa marcação.
- **Nota de correção (2026-12-11, 02:42, antes da busca):** na primeira redação desta entrada, o valor decimal da semente foi digitado errado (2679412061). O valor correto, calculado por `int("9fb4965d", 16)`, é **2679412317**. A definição da semente não mudou.

### D-028 — 2026-12-11 — Execução da busca e primeira etapa da seleção; obstáculo para montar R
- **Status:** 🔄 (registro de execução; obstáculo aguarda decisão do pesquisador)
- **Busca:** PubMed (ferramenta MCP), `"Cochrane Database Syst Rev"[Journal] AND 2026/05/01:2026/12/31[Date - Publication]`, executada em 2026-12-11 (BRT): **231 registros**.
  - Lista ordenada: `Selecao_PRIVADO/01_candidatos_ordenados.txt`, SHA-256 `5edbbf8db6daff5026eb3f06ab556c9cc1be722b201ca94d91390beb7c200467`.
  - Ordem sorteada (semente 2679412317, D-027): `Selecao_PRIVADO/02_candidatos_embaralhados.txt`, SHA-256 `c8e702fa5e628e9b6c9710615f695843b5537777352be6cba789153c69b35997`.
- **Etapa 1 (tipo de publicação e acesso aberto, via API do Europe PMC):**
  - 88 protocolos.
  - 129 revisões sem acesso aberto, excluídas pelo E5.
  - 5 publicações que não são revisões de intervenção: 3 editoriais, 1 carta, 1 revisão metodológica.
  - **9 revisões de intervenção com texto aberto seguem para E2 a E4.** Nenhuma trata de TEA ou de orbitopatia de Graves.
  - Registro: `Selecao_PRIVADO/03_triagem_etapa1.md`, SHA-256 `82a6b9de239aeac2d8c6c8fc1725c1748e831373d708ba28456d18928e76c680`.
- **Transparência:** antes de seguir a ordem sorteada, o assistente consultou por engano os metadados de três candidatas fora de ordem (PMIDs 42757654, 42445958 e 42905124) e de um PMID alheio à busca. A avaliação de elegibilidade seguiu estritamente a ordem sorteada, de modo que o engano não afetou a seleção.
- **Obstáculo para montar R:**
  - O XML das revisões (Europe PMC) traz as tabelas *Summary of findings* e os resultados agregados por desfecho, mas **não os dados por ensaio**. Esses dados estão só nos gráficos de floresta, em imagem.
  - A API devolve esses gráficos apenas em miniatura (100 × 100 px), ilegível.
  - O site europepmc.org e a Cochrane Library (www.cochranelibrary.com), liberados no ambiente nesta data com aprovação do pesquisador, **recusam o acesso automatizado** (HTTP 403 do próprio site). Não houve tentativa de contornar a recusa.
  - Consequência: com o acesso atual, o assistente não consegue montar R nem verificar o E4, que exige saber quais ensaios compõem cada meta-análise.

### D-029 — 2026-12-11 — Independência de modelo: a IA como componente substituível e qualificado
- **Status:** 🔄 (proposta do assistente em resposta à pergunta do pesquisador; aguarda confirmação)
- **Pergunta do pesquisador:** se o protocolo usa IA, como pode não depender dela? E como garantir que trocar o modelo (OpenAI, Claude, DeepSeek etc.) não produza resultados discordantes?
- **Resposta-princípio:** não é possível garantir, e o protocolo não vai alegar, que modelos diferentes produzam as mesmas saídas. O que o protocolo garante é que o **dado final não dependa do modelo**. O modelo influencia apenas quantos erros são detectados e quanto tempo se gasta, e isso é medido.
- **Proposta (4 elementos):**
  1. **A IA é detector, nunca fonte.** Nenhum valor entra no conjunto final por vir do modelo. Toda divergência é resolvida pelo pesquisador no documento-fonte, com citação literal e localização (R4, S7). O modelo só aponta onde olhar de novo.
  2. **Especificação por função, não por marca.** O protocolo define um contrato:
     - entrada: texto do artigo e formulário congelado;
     - saída: valor, citação literal, localização e "não relatado".
     A unidade qualificada é o conjunto **modelo + versão + prompt + parâmetros**.
  3. **Qualificação local antes do uso** (S5 estendido à extração; maturidade PE). O modelo roda num conjunto com respostas conhecidas e precisa atingir limiares pré-especificados:
     - (a) detectar erros semeados (erros conhecidos inseridos numa cópia de uma extração correta);
     - (b) produzir citações verificáveis, encontradas literalmente na fonte;
     - (c) manter uma taxa de alarmes falsos tolerável.
     Se o modelo for trocado, a qualificação é refeita. Um modelo não qualificado não é usado, e o protocolo segue com H0 e H1.
  4. **Desfecho de segurança:** contar as **mudanças de correto para incorreto** feitas na reconciliação (o pesquisador convencido por um valor errado do modelo). É o principal risco que um modelo pode introduzir no dado final.
- **Análise de robustez entre modelos (proposta; decisão pendente):**
  - Depois do desmascaramento e da adjudicação, rodar a Camada 2 com outros modelos, de outros fornecedores, sobre o mesmo conjunto de avaliação.
  - Medir, para cada modelo: a proporção dos erros residuais da H1 que ele teria apontado, os alarmes falsos e as citações fabricadas.
  - Não exige trabalho humano adicional, só custo de API. O resultado final de cada modelo é **simulado** e declarado como tal.
  - Restrições:
    - (a) usar modelos com data de corte até 2026-04-30, ou declarar o risco de contaminação;
    - (b) não usar esta sessão do assistente, que montou R. Se um modelo Claude for usado, será por API, em contexto novo, com declaração.
- **Alegação prevista no artigo:** "com um modelo qualificado, o protocolo atingiu X; na análise de robustez, a variação entre modelos foi Y". Nunca "qualquer modelo produz o mesmo resultado".

### D-030 — 2026-12-11 — Aprovação do D-029 e da transferência mascarada; pré-checagem de E2 e E3
- **Status:** ✅ (decisões do pesquisador: "sim" ao D-029 e à transferência mascarada)
- **D-029 confirmado:** IA como detector substituível e qualificado, desfecho de segurança "de correto para incorreto" e análise de robustez entre modelos (a escolha dos modelos fica para antes do registro do protocolo).
- **Transferência mascarada (procedimento aprovado):**
  1. O assistente fornece apenas links diretos para o PDF completo (`/pdf/full`) das revisões candidatas, identificadas só pelo código CD.
  2. O pesquisador configura o navegador para baixar PDFs sem abri-los e envia os arquivos à sessão sem abri-los.
  3. Se algum link abrir uma página, o pesquisador fecha sem ler e avisa. Qualquer exposição acidental é registrada.
  4. Limitação declarada no artigo: a referência foi transferida pelo pesquisador, sob procedimento de mascaramento, porque os sites recusam acesso automatizado (D-028).
- **Pré-checagem de E2 e E3 pelo XML aberto** (só o número de estudos e o tipo de medida, sem copiar resultados): das 9 candidatas, **3 foram excluídas pelo E2** (no máximo 2 ensaios por desfecho do *Summary of findings*). **6 aguardam o PDF** para a checagem do E4 e do desenho de grupos paralelos. Registro: `Selecao_PRIVADO/04_triagem_etapa2_E2E3.md`, SHA-256 `0ddef4ea0d25e309f6414644c0e95bd5056690d15132d3e079c9eaf779df8817`.
- **Atenção:** se menos de 4 das 6 forem elegíveis, a regra de ampliação do E1 (janela a partir de 2025-01-01) será acionada, conforme os critérios congelados.

### D-031 — 2026-12-11 — Recebimento das revisões e regra de escolha da meta-análise-alvo (fixada antes de examinar os dados por ensaio)
- **Status:** ✅ registro / regra operacional do assistente (detalha a seção 1 dos critérios congelados, sem alterá-los)
- **Recebidos do pesquisador** (2026-12-11), pela transferência mascarada do D-030: **5 de 6** arquivos, em formato texto (.md), não em PDF.
  - Guardados em `03_Evaluation_Extraction/Referencia_PRIVADO/fontes_revisoes/` (somente leitura), com hashes em `SHA256SUMS.txt`.
  - Falta o CD016389.
  - A forma de conversão de PDF para texto será perguntada ao pesquisador e registrada.
- **Regra de escolha da meta-análise-alvo** (fixada antes de examinar os gráficos de floresta):
  1. Percorrer os desfechos na ordem em que aparecem nas tabelas *Summary of findings* (SoF 1 primeiro, depois SoF 2, e assim por diante).
  2. Para cada desfecho, identificar a meta-análise correspondente e verificar: pelo menos 3 ensaios randomizados de grupos paralelos (cluster e crossover não contam); desfecho dicotômico ou contínuo; e pelo menos 3 desses ensaios com texto completo gratuito.
  3. A primeira meta-análise que atender aos três requisitos é a meta-análise-alvo 1.
  4. Se ela for dicotômica e houver adiante uma contínua que também atenda, esta vira a meta-análise-alvo 2, e vice-versa. No máximo 2 por revisão.
  5. Subgrupos: usar o total combinado da meta-análise quando houver. Ensaios com vários braços: seguir o par de braços que a revisão usou.
- **Mascaramento nas ferramentas:** durante a montagem de R, os números aparecem nas saídas das ferramentas do assistente. O pesquisador foi orientado a não expandir esses detalhes na interface.

### D-032 — 2026-12-11 — Etapa 3 da seleção (E4 e desenho), em andamento
- **Status:** ⏳ em andamento
- **Arquivos recebidos:** 5 de 6. O pesquisador reenviou os mesmos 5 arquivos; os hashes conferem com os primeiros. Falta o CD016389.
- **Formato:** os gráficos de floresta aparecem como tabelas de texto nos arquivos recebidos, o que permite montar R.
- **Progresso** (detalhes em `Selecao_PRIVADO/05_triagem_etapa3_E4_parcial.md`, SHA-256 `ec23dc57f29b4cbb1124225d63da470545df9d27407306322733b712d06bdded`):
  - 1ª candidata na ordem sorteada: **provavelmente elegível**, com pelo menos 3 ensaios no PMC; seria a revisão de desenvolvimento. Falta confirmar o desenho dos ensaios.
  - 2ª candidata: **provavelmente excluída pelo E4** (só 2 ensaios no PMC). Falta verificar o acesso aberto pelo editor.
- **Pendência técnica:** a busca da API do Europe PMC está indisponível (HTTP 503, "temporarily unavailable") desde a tarde de 2026-12-11. A verificação de acesso aberto pelo editor será retomada quando ela voltar.
- **Incidente de mascaramento a registrar:** durante a localização dos ensaios, números de uma revisão (dados por ensaio) e o resumo de um ensaio apareceram nas saídas das ferramentas do assistente. O pesquisador será orientado a não expandir os detalhes das ferramentas nesta fase e a informar se viu algo.
- **Achado para o piloto:** na revisão de desenvolvimento, os desfechos do *Summary of findings* são todos dicotômicos. O piloto não testaria o formulário de dados contínuos (decisão pendente do pesquisador).

### D-033 — 2026-12-11 — 6º arquivo recebido, conversão dos PDFs e piloto de dados contínuos
- **Status:** ✅ (respostas do pesquisador)
- **6º arquivo:** CD016389.md recebido e guardado em `Referencia_PRIVADO/fontes_revisoes/`, com hash acrescentado a `SHA256SUMS.txt`.
- **Conversão:** o pesquisador informou que converteu os PDFs em texto (.md) num serviço online, para reduzir o consumo de tokens.
  - **Consequências a declarar:** (a) R foi montada a partir de uma conversão automática, que pode desalinhar tabelas ou trocar caracteres; (b) a conversão pode ter exibido o conteúdo na tela (a confirmar com o pesquisador).
  - **Mitigação:** como já previsto no D-021, toda divergência entre as camadas e R é adjudicada na fonte, sem presumir que R esteja correta. Os PDFs originais devem ser guardados sem abrir até o fim da Camada 2, para conferir na fonte os valores de R que pareçam ambíguos.
- **Piloto de dados contínuos (aprovado):** a revisão de desenvolvimento só tem desfechos dicotômicos no *Summary of findings*. A parte contínua do formulário e do prompt será pilotada com 2 ou 3 ensaios de uma revisão Cochrane publicada **antes** da janela do E1, fora do conjunto sorteado. O piloto serve apenas para ajustar formulário e prompt; não entra em nenhuma medida de acurácia. A escolha desse material será registrada.

### D-034 — 2026-12-11 — Operacionalização de "texto completo gratuito" (E4), fixada antes da checagem pelo editor
- **Status:** ✅ regra operacional do assistente (detalha o E4 dos critérios congelados, sem alterá-lo)
- **Motivo:** a busca do Europe PMC continua indisponível (HTTP 503). O OpenAlex (api.openalex.org, host já liberado) informa a situação de acesso aberto de cada artigo.
- **Regra:** um ensaio atende ao E4 se o artigo usado pela revisão Cochrane estiver:
  - (a) no PMC (PMCID no PubMed), ou
  - (b) gratuito no site do editor, segundo o OpenAlex: `oa_status` igual a gold, diamond, hybrid ou bronze.
- **Não conta:** "green" isolado (só cópia de repositório), porque a versão do autor pode diferir da publicada que a revisão usou.
- **Registro:** a data da consulta fica registrada, porque o status "bronze" pode mudar com o tempo.

### D-035 — 2026-12-11 — Resultado da janela pós-corte e acionamento da regra de ampliação do E1
- **Status:** ✅ (aplicação de regra pré-especificada; nenhuma decisão nova)
- **Resultado:** das 6 revisões que chegaram à etapa 3, **2 são elegíveis**: a 1ª na ordem sorteada vai para o **desenvolvimento** e outra vai para a **avaliação**. As demais foram excluídas: 3 pelo E4 (menos de 3 ensaios com texto gratuito) e 1 pelo E5 (dados por ensaio só em material suplementar online). Registro privado em `Selecao_PRIVADO/06_triagem_etapa3_resultado.md`, SHA-256 `26f3d6c6e95ca1ea7a917d25c1714ec1ac16bd562535667b63f0fbdc0a00d7c6`.
- **Regra de ampliação acionada** (critérios v1.0, E1): com menos de 4 elegíveis, a janela passa a incluir publicações **a partir de 2025-01-01**.
- **Operacionalização (fixada antes da nova busca):**
  1. Nova busca no PubMed, com a mesma estratégia, para o período de 2025-01-01 a 2026-04-30.
  2. Os novos candidatos são ordenados por PMID e embaralhados com a **mesma semente** (2679412317). Essa ordem é anexada **depois** da ordem original, que já foi esgotada.
  3. As duas revisões já elegíveis mantêm seus papéis.
  4. A avaliação segue a ordem até haver de 3 a 5 revisões de avaliação ou até a meta de 30 a 50 pares ensaio × desfecho, o que vier primeiro dentro do prazo.
- **Limitação a declarar:** revisões publicadas antes de 2026-04-30 podem estar no treinamento do GPT-6.1 Sol. Análise pré-especificada: o desempenho da Camada 2 será relatado separadamente para revisões publicadas antes e depois do corte (descritivo, dado o n pequeno).
- **Esclarecimento da regra de parada (2026-12-11, antes da nova busca):** a inclusão de revisões de avaliação para quando ocorrer o primeiro destes eventos:
  - (a) houver pelo menos 3 revisões de avaliação **e** pelo menos 30 pares ensaio × desfecho;
  - (b) houver 5 revisões de avaliação.
  Se nenhum dos dois ocorrer, a avaliação segue com o que houver e declara o tamanho alcançado.

### D-036 — 2026-12-11 — Busca ampliada executada e etapa 1 da ampliação
- **Status:** ⏳ em andamento
- **Busca:** PubMed, mesma estratégia, período de 2025-01-01 a 2026-04-30, executada em 2026-12-11: **539 registros**, sem sobreposição com a busca original.
  - Lista ordenada: `Selecao_PRIVADO/07_ampliacao_candidatos_ordenados.txt`, SHA-256 `6d41d8a5b065c420ed291c03ccf2ca1e84adea6e17d4a857c794532de7ccb1df`.
  - Ordem sorteada (semente 2679412317): `08_ampliacao_embaralhados.txt`, SHA-256 `17755afab71bfa577b454ba8b71917e24f3738008587052ee52228b5e6211505`.
- **Etapa 1** (registro: `09_ampliacao_etapa1.md`, SHA-256 `c4ea0b2a5103497b381cc1a409824c4f997ae023203076b02754b9e9b9f6743a`):
  - A situação de acesso foi obtida pelo **OpenAlex**, porque a busca do Europe PMC seguia indisponível.
  - Passam as revisões gratuitas no site do editor (gold, hybrid ou bronze), excluídos protocolos e publicações que não são revisões de intervenção.
  - **Diferença de instrumento a declarar:** na janela pós-corte foi usado o indicador de acesso aberto do Europe PMC; na ampliação, o do OpenAlex.
- **Próximo passo:** pedir ao pesquisador, pela transferência mascarada (D-030), os PDFs das 10 primeiras revisões da ordem que passaram na etapa 1. Os links são entregues em ordem de código CD, não na ordem do sorteio.
- **Correção (2026-12-11, antes de pedir os PDFs):** o filtro automático de título excluiu por engano uma revisão de intervenção do tipo "test-and-treat" (efeito de uma estratégia de teste sobre desfechos de pacientes), confundindo-a com revisão de acurácia diagnóstica. A exclusão foi revertida manualmente e anotada no registro, cujo novo SHA-256 é `b651d5d614463369e04971524a59b8c81cddd843f89780e185c4503c7f325402`. Os demais registros excluídos por tipo só serão conferidos manualmente se chegarem a ser alcançados na ordem.

### D-037 — 2026-12-11 — Confirmação sobre a conversão dos PDFs
- **Status:** ✅ (informação do pesquisador)
- O pesquisador informou que o serviço de conversão **não exibiu o conteúdo**: os arquivos foram só baixados e convertidos, sem leitura. Isso fecha a pendência (b) do D-033.

### D-038 — 2026-12-11 — Lote 2 da ampliação concluído e seleção encerrada
- **Status:** ✅ decidido (regra já fixada no D-035; o compromisso de encerrar a seleção neste lote foi comunicado ao pesquisador antes do envio dos arquivos)
- **Arquivos recebidos** pela transferência mascarada (D-030), por volta de 04h20 (horário de Brasília): CD016194, CD014889, CD015538, CD012503 e CD014624.
  - Guardados como somente leitura em `Referencia_PRIVADO/fontes_revisoes/`. Hashes SHA-256 em `SHA256SUMS.txt`.
- **Resultado do lote 2** (os 10 arquivos, na ordem sorteada):

| Ordem | Revisão | Resultado | Motivo |
|---|---|---|---|
| A3 | CD006606 | excluída | E2: no máximo 2 ensaios por desfecho do SoF |
| A6 | CD012572 | excluída | E4: menos de 3 ensaios gratuitos |
| A28 | CD015381 | excluída | E5: análises só no material suplementar, sem gráficos de floresta no PDF |
| A31 | CD013764 | excluída | E5: idem |
| A37 | CD015786 | excluída | E4: menos de 3 ensaios gratuitos |
| A39 | CD016194 | excluída | E2: no máximo 2 ensaios por desfecho do SoF; análises também fora do PDF |
| **A43** | **CD014889** | **elegível: AVALIAÇÃO nº 2** | Ver detalhes abaixo |
| A45 | CD015538 | excluída | E5: análises no material suplementar |
| A59 | CD012503 | excluída | E5: idem |
| A60 | CD014624 | excluída | E4: a comparação com 3 ou mais ensaios (brexanolona contra placebo) tem só ensaios fechados (Kanes 2017; Meltzer-Brody 2018) segundo o OpenAlex. A comparação com zuranolona tem 2 ensaios (falha no E2) |

- **CD014889** (preservação contra ligadura da veia ázigos na atresia de esôfago; publicada em Issue 1, 2025, como revisão nova):
  - Meta-análise-alvo: primeiro desfecho do SoF, mortalidade por qualquer causa, desfecho dicotômico (RR), 6 ECR com neonatos, desenho paralelo.
  - Ensaios gratuitos segundo a regra do D-034:
    - Askarpoor 2021: OpenAlex diamond, em inglês;
    - Fathi 2015: no PMC;
    - Rashid 2012: no PMC e diamond.
  - Ensaios não gratuitos:
    - Daboos 2023: preprint no Research Square, só "green". A regra do D-034 foi mantida sem exceção, e ele não entra;
    - Sharma 2007: fechado;
    - Upadhyaya 2007: fechado.
  - A revisão só tem meta-análises dicotômicas, portanto há 1 meta-análise-alvo e **3 pares ensaio × desfecho**.
- **CD012023, meta-análise-alvo 2 (pendência anterior):** todas as meta-análises da revisão são contínuas (variância inversa), e não há dicotômica. Fica 1 meta-análise-alvo, com **6 pares**.
- **Pré-filtro automático (`scripts/prefiltro_xml.py`):**
  - Testado na A39, concordou com o PDF.
  - Rodado em paralelo nas 24 candidatas seguintes, devolveu zero para 23 delas. É falha do instrumento: provavelmente respostas de erro do servidor sob requisições paralelas, que o script conta como zero.
  - **Nenhuma decisão de seleção usou esse resultado.**
- **Encerramento da seleção:** nenhuma regra de parada do D-035 foi atingida. Vale a cláusula final do D-035: "segue-se com o que houver e declara-se o tamanho".
  - Conjunto final:
    - **desenvolvimento:** CD010216;
    - **avaliação:** CD012023 (janela pós-corte) e CD014889 (ampliação, anterior ao corte do modelo).
  - Tamanho: **9 pares ensaio × desfecho**, abaixo da meta de 30 a 50.
  - Itens de dado: cerca de 36 nos ensaios contínuos (média, DP e n por braço) e 12 nos dicotômicos (eventos e n por braço).
  - **Limitação a declarar:** a avaliação passa a ser descrita como **avaliação de viabilidade**, com precisão limitada.
    - Os resultados de CD012023 e CD014889 serão relatados separadamente (antes e depois do corte), como pré-especificado no D-035.
    - A análise de sensibilidade do D-027 (ensaios presentes em versão anterior da revisão) não se aplica à CD014889, que é revisão nova.
- **Nota de mascaramento:** a saída de `analises.py` mostrou estatísticas de heterogeneidade (não dados por ensaio) de uma análise da CD012023. Daqui em diante, todos os dígitos das saídas das ferramentas sobre fontes de referência serão mascarados.
- **Pendência:** confirmar com o pesquisador se ele abriu o PDF da CD014889 ao baixar (checagem de exposição para a avaliação mascarada).

### D-039 — 2026-12-11 — Checagem de exposição e correção da classificação do D-038
- **Status:** ✅ (informação do pesquisador) + ⚠️ correção; decisão pendente com o pesquisador
- **Checagem de exposição (04:28, horário de Brasília):** o pesquisador informou que **não abriu nenhum** dos 5 PDFs do segundo envio. Só os baixou. Isso fecha a pendência do D-038.
- **Correção do D-038** (feita depois de o pesquisador questionar a decisão):
  - O D-038 classificou o encerramento da seleção como "regra já fixada no D-035". **Essa classificação está errada.**
  - O item 4 do D-035 manda seguir a ordem sorteada até atingir a regra de parada **ou até o prazo**. A ordem não se esgotou: depois da A60 ainda há candidatas da ampliação que passaram na etapa 1. O prazo também não chegou.
  - A cláusula "segue-se com o que houver" vale quando o prazo acaba sem atingir a regra de parada, não para uma parada antecipada.
  - Interromper em 9 pares por causa da carga de trabalho do pesquisador é, portanto, uma **emenda ao procedimento**, motivada por viabilidade. Deve ser relatada como emenda, e não como aplicação de regra.
  - A emenda foi feita sem nenhum dado extraído (avaliação mascarada), então não depende de resultado. Ela reduz a precisão, mas não direciona o resultado.
  - O texto do D-038 fica como está (o log só recebe acréscimos). Esta entrada o corrige.
- **Pendente:** o pesquisador escolhe entre:
  - (A) seguir a ordem sorteada, com prazo de encerramento fixado antes de examinar novas candidatas;
  - (B) manter os 9 pares e declarar a emenda.

### D-040 — 2026-12-11 — Opção A aprovada; regra de transparência; origem do número 30; cálculo formal do tamanho amostral
- **Status:** ✅ (decisões do pesquisador) + ⏳ uma decisão pendente (tamanho-alvo)
- **Decisão do pesquisador (cerca de 04h30, horário de Brasília):**
  - Opção A do D-039: seguir a ordem sorteada.
  - Encerramento da seleção fixado em **2026-12-18**, antes de examinar novas candidatas.
  - Instrução adicional do pesquisador: "seguir com as triagens até atingir o número mínimo".
- **Regra de transparência (instrução do pesquisador, vale daqui em diante):**
  - Toda decisão ou escolha operacional do assistente é comunicada ao pesquisador na mensagem seguinte, com o número da entrada do log.
  - Isso inclui escolhas de método, de ferramenta, de parâmetro e de número.
  - Esta regra substitui o compromisso anterior de "resolver sozinho as decisões operacionais".
- **Origem do número 30 (esclarecimento pedido pelo pesquisador):**
  - A meta de 30 a 50 pares **não veio de cálculo**. Foi uma meta de viabilidade proposta pelo assistente na Matriz v0.1 (2026-12-10) e copiada para os critérios v0.1, v0.2 e v1.0, seção 4.
  - A justificativa escrita nos critérios era: "estudo de viabilidade e estimativa, não um teste de hipótese com poder calculado (D-015)".
  - **Inconsistência encontrada:** o D-015 define uma "hipótese principal" de superioridade (H2 melhor que H0), que exigiria cálculo de poder. Os critérios dizem que não haveria esse cálculo.
- **Origem do número 2% da mensagem anterior:** é a regra do três (com zero erros em n itens, o limite superior do IC 95% é cerca de 3/n).
  - 48 itens = 6 pares contínuos × 6 números + 3 pares dicotômicos × 4 números.
  - 150 itens = 30 pares × cerca de 5 números.
  - Foi uma ilustração. Supõe zero erros e itens independentes, então subestima a incerteza real.
- **Cálculo formal (v0.1, feito antes de qualquer dado extraído):**
  - Arquivos: `03_Evaluation_Extraction/Tamanho_Amostral/calculo_tamanho_v0.1.py`, SHA-256 `1f38d29203c5469204d7c474c1cdcddb5c87abe66c668e02e4fcc317c4b72901`, e a saída `saida_calculo_tamanho_v0.1.txt`, SHA-256 `b9c06b461bd2fd1f6f647f578d75b41f45f633acdc79b82dfce9652826a3b924`.
  - Método: McNemar exato bicaudal, alfa 0,05, poder 80%, com unidade par ensaio × desfecho, H0 contra H2 pareados. Fração de pares que o H2 torna errados: 1%.
  - Cenários: erro em H0 de 15%, 25% ou 35% dos pares; o H2 corrige 40%, 60% ou 80% desses erros.
  - Fontes dos cenários, via PubMed:
    - Horton 2010 (doi:10.1016/j.jclinepi.2009.04.007): erro de 28 a 31% em extração individual;
    - Gøtzsche 2007 (doi:10.1001/jama.298.4.430): 63% das meta-análises com SMD tinham erro em pelo menos 1 de 2 ensaios, o que equivale a cerca de 39% de erro por ensaio;
    - Jones 2005 (doi:10.1016/j.jclinepi.2004.11.024): erros em 20 de 34 revisões Cochrane;
    - Mathes 2017 (doi:10.1186/s12874-017-0431-4): até 50%;
    - Buscemi 2006 (doi:10.1016/j.jclinepi.2005.11.010): a extração dupla reduziu os erros em cerca de 18% em termos relativos;
    - Gartlehner 2025 (Ann Intern Med; nota da Matriz v0.1): acurácia de 89% no braço só humano.
  - Resultado: no cenário central (25% de erro, 60% corrigidos), são precisos **cerca de 64 pares**. Nos cenários possíveis, de **30 a 228 pares**. O agrupamento dos pares dentro das revisões aumenta esses números.
  - Poder com 30 pares no cenário central: cerca de 23%. Com 9 pares: cerca de 0%.
  - Precisão descritiva, com erro de 25% em H0: meia-largura do IC 95% de cerca de 15 pontos percentuais com 30 pares, 28 com 9 pares e 11 com 64 pares.
- **Pendente (decisão do pesquisador):**
  - (1) estudo de **estimativa** com 30 pares, justificado pela precisão. A hipótese do D-015 passa a ser exploratória;
  - (2) estudo **confirmatório**, com cerca de 64 pares ou mais, o que provavelmente não cabe no prazo de 18/12 nem na janela de extração.

### D-041 — 2026-12-11 — Pré-filtro v2: só condições necessárias, sem contar erro como zero
- **Status:** ✅ decisão operacional do assistente, comunicada ao pesquisador (regra de transparência do D-040)
- **Problema do pré-filtro v1:** o Europe PMC só entrega o texto completo (XML) das revisões do subconjunto aberto. Para as demais, responde com erro 500. O v1 contava essa falha como "zero ensaios" e por isso devolveu zero em 23 de 24 candidatas. Nenhuma decisão usou esse resultado (D-038).
- **Pré-filtro v2** (`Referencia_PRIVADO/scripts/prefiltro_v2.py`, SHA-256 `853a4d874933ad023daf6e1a89a88647e53d19f23135ff35f8148f8409531bb8`):
  - Só aplica **condições necessárias**: uma candidata é excluída apenas quando é certo que falha. Na dúvida, o PDF é pedido.
  - **E2 pelo resumo (OpenAlex):** se o maior número de estudos incluídos citado no resumo for menor que 3, a revisão não pode ter uma meta-análise com 3 ou mais ECR.
  - **E2, E4 e E5 pelo XML aberto, quando existir:**
    - E2: no máximo 2 ECR por desfecho do SoF;
    - E4: menos de 3 estudos com referência gratuita, pela regra do D-034;
    - E5: o texto diz "Analysis x.y in Supplementary material".
  - Falha de acesso aparece como ERRO e a candidata **não** é excluída.
  - Só o número de estudos incluídos é exibido, e os resultados nunca. Os dígitos dos trechos de diagnóstico foram mascarados.
- **Validação antes do uso** (6 revisões com PDF já conferido):
  - Excluiu corretamente a A39 (E2).
  - Não excluiu a A43, que é elegível.
  - Não detectou as falhas de A6, A45, A59 e A60, porque o XML delas não está disponível ou o mapeamento das referências falhou. Isso era esperado: essas falhas só aparecem no PDF.
  - Nenhuma exclusão indevida.
- **Execução (04:50, horário de Brasília):** nas 85 candidatas restantes da ordem (A61 a A539), em sequência. Saída: `Selecao_PRIVADO/10_prefiltro_v2_saida.txt`.
- **Uso:** os PDFs serão pedidos na ordem sorteada, só das candidatas com veredito PEDIR-PDF.

### D-042 — 2026-12-11 — Erros do pré-filtro v2 encontrados na conferência manual; versão v2.1
- **Status:** ✅ decisão operacional do assistente, comunicada ao pesquisador (D-040)
- **Primeira rodada do v2** (85 candidatas; saída: `Selecao_PRIVADO/10_prefiltro_v2_saida.txt`): 5 EXCLUI-E2, 1 EXCLUI-E4, 2 EXCLUI-E5, 77 PEDIR-PDF.
- **Conferência manual das exclusões**, com os trechos dos resumos e os dígitos mascarados:
  - A325, A332 e A442: exclusões corretas. Os resumos dizem que foram incluídos 2 estudos, 1 ECR e 2 ensaios, respectivamente.
  - **A368: exclusão errada.** O resumo diz "This update includes one additional trial… Sixteen trials… met the inclusion criteria". O parser leu "um ensaio adicional" e não reconheceu os dezesseis.
  - **A481: exclusão errada.** O resumo diz "One hundred and two trials… were included", e o parser leu "two trials".
  - **A223 (E4): exclusão não comprovada.** O mapeamento do XML achou só 4 estudos citados, e não há como saber se isso cobre todos os incluídos.
- **Correções (v2.1, antes de qualquer uso dos vereditos):**
  1. Números por extenso convertidos em dígitos antes da leitura ("one hundred and two" passa a valer 102).
  2. Contagens precedidas de "additional", "new", "further" ou "more" são ignoradas, porque indicam o acréscimo de uma atualização, não o total.
  3. A janela para "met the inclusion criteria" foi ampliada para até 250 caracteres dentro da mesma frase.
  4. O E4 pelo XML só exclui quando o número de estudos mapeados é maior ou igual ao número de incluídos citado no resumo.
  - Testes de unidade com as frases que falharam: todos corretos.
- **Nova regra operacional:** **toda exclusão automática é conferida manualmente** pelo trecho mascarado do resumo ou do XML antes de ser aceita. Se não for confirmada, a candidata vira PEDIR-PDF.
- v2.1: SHA-256 `9d37d39b7890b654fdcf55bc8815d56cfc2fc563f4d6f26f63568ad5b641eecc`. Rodado de novo nas 6 revisões de validação e nas 85 candidatas. Saída: `Selecao_PRIVADO/11_prefiltro_v2.1_saida.txt`.
- Os resultados da v2 (arquivo 10) não foram usados para nenhuma decisão.

### D-043 — 2026-12-11 — O pesquisador escolhe o estudo CONFIRMATÓRIO; novo tamanho-alvo e nova regra de parada
- **Status:** ✅ decisão do pesquisador (04:57, horário de Brasília). Detalhes operacionais propostos pelo assistente e comunicados (D-040). Prazo da seleção pendente.
- **Decisão:** a hipótese principal do D-015 continua **confirmatória**: H2 erra menos que H0, na unidade par ensaio × desfecho, testada por McNemar. A meta de viabilidade de 30 a 50 pares da seção 4 dos critérios v1.0 fica substituída.
- **Tamanho-alvo** (cálculo v0.2: `Tamanho_Amostral/calculo_tamanho_v0.2.py`, SHA-256 `54d599dec0ea1cb1f108136e018d6dd3f92c0d7428f6fc37eaf1a79dd429c212`):
  - Ponto de partida: cenário central do v0.1, com **64 pares** (poder de 80%, alfa de 0,05).
  - Ajuste pelo agrupamento dos pares dentro das revisões: efeito de desenho 1 + (m − 1) × CCI, com m = 4,5 pares por revisão (média das 2 revisões de avaliação já selecionadas) e CCI suposta de 0,05.
    - A CCI de 0,05 é uma suposição, sem dado para estimá-la.
    - Sensibilidade: CCI de 0,10 → 87 pares; CCI de 0,20 → 109 pares.
  - **Meta: 76 pares ensaio × desfecho de revisões de avaliação.**
  - A análise principal vai considerar o agrupamento (McNemar ajustado para dados agrupados, Obuchowski 1998, ou equivalente). Os detalhes ficam para o plano de análise, antes do registro no OSF.
- **Nova regra de parada** (substitui as regras (a) e (b) do D-035, antes de examinar novas candidatas):
  - A seleção segue a ordem sorteada até que as revisões de avaliação somem **76 pares ou mais**.
  - Não há mais teto de 5 revisões. O D-031 continua valendo: no máximo 2 meta-análises por revisão, uma de cada tipo.
- **Consequências comunicadas ao pesquisador:**
  - Hoje há 9 pares; faltam cerca de 67.
  - Pelo rendimento até agora (3 elegíveis em 16 revisões abertas), devem ser necessários dezenas de PDFs, possivelmente todo o conjunto restante.
  - Se o conjunto se esgotar antes da meta, será preciso uma nova ampliação do E1, a decidir antes de olhar os novos candidatos.
  - A carga de extração em janeiro aumenta muito (cerca de 50 a 65 artigos de ensaios, nas camadas H0, H1 e H2).
- **Pendências:**
  - (1) prazo da seleção: o 18/12 (D-040) provavelmente não basta. Decisão do pesquisador;
  - (2) critérios v1.1 com a seção 4 e a regra de parada novas (o documento congelado exige nova versão para qualquer mudança), a emitir depois da decisão sobre o prazo.

### D-044 — 2026-12-11 — Resultado do pré-filtro v2.1, conferência manual e lote 3 de PDFs
- **Status:** ✅ decisão operacional do assistente, comunicada ao pesquisador (D-040)
- **Validação da v2.1** (6 revisões com PDF conferido): os mesmos vereditos da v2. A A39 foi excluída corretamente pelo E2, e não houve exclusão indevida.
- **85 candidatas** (saída: `Selecao_PRIVADO/11_prefiltro_v2.1_saida.txt`, SHA-256 `a8b33c031b489a417d136910163417444b7db6ef9a4a4d305f11a0e530f15725`):
  - **3 EXCLUI-E2, confirmadas à mão pelo resumo:**
    - A325: "We included two studies";
    - A332: "We found only one RCT";
    - A442: "Two trials met the inclusion criteria".
  - **2 EXCLUI-E5, confirmadas à mão pelo XML:**
    - A385: "Analysis x.y in Supplementary material", sem figuras de análise;
    - A485: idem.
  - **80 PEDIR-PDF**, incluindo A223, A368 e A481, que a v2 tinha excluído por engano (D-042).
- **Lote 3:** as 20 primeiras candidatas com veredito PEDIR-PDF na ordem sorteada, da A61 à A189.
  - Registro privado: `Selecao_PRIVADO/12_lote3_ordem.md`, SHA-256 `f929dc381b78feb3339176c951677d466358339921ffc11ca3afe8ce3c777de8`.
  - Os links vão ao pesquisador **em ordem de código CD** (`03_Evaluation_Extraction/Lote3_links_para_download.txt`), seguindo a transferência mascarada do D-030: só baixar, sem abrir.
- **Tamanho do lote:** 20, em vez de 10, por causa da meta de 76 pares (D-043).

### D-045 — 2026-12-11 — Princípio do projeto: rigor acima de prazo; nenhum limite de data
- **Status:** ✅ decisão do pesquisador (05:05, horário de Brasília)
- **Decisão (palavras do pesquisador, em resumo):** não há mais datas-limite. O trabalho segue "do jeito certo, com quantas análises forem necessárias, no tempo que for necessário", mesmo que a primeira etapa leve meses.
- **O que deixa de valer:**
  - a meta de seleção em 18/12 (D-040);
  - a proposta de limite em 28/12 (D-043), que nunca chegou a ser aprovada;
  - o cronograma anterior: registro no OSF até 31/12, execução de 01 a 21/01, análise de 22 a 31/01 e apresentação aos professores em 01/02/2027;
  - a expressão "conforme o tempo disponível até 2027-01-31" da seção 4 dos critérios.
- **O que passa a valer:**
  - O fim de cada etapa é definido **só por critérios metodológicos** (por exemplo, o tamanho amostral), nunca pelo calendário.
  - Se o conjunto de candidatas se esgotar antes da meta, a janela de datas é ampliada por regra fixada antes de olhar os novos candidatos.
  - Os critérios serão reemitidos como v1.1.
- **Consequência para o relato:** as decisões tomadas antes por pressão de tempo continuam no log e serão descritas como tal. As que já foram revertidas (D-038 e D-039) ficam registradas.

### D-046 — 2026-12-11 — Menos suposições no tamanho amostral: piloto interno e menor melhora relevante
- **Status:** ⏳ proposta do assistente, em resposta à crítica do pesquisador ("está se prendendo muito a suposições"). A menor melhora relevante é decisão pendente do pesquisador.
- **Diagnóstico:** o cálculo do D-043 dependia de três tipos de entrada, tratados todos como "suposição". Isso estava errado, porque são coisas diferentes:
  1. **Parâmetros de incômodo**, que podem ser **estimados com dados** e não precisam ser chutados: a proporção de pares com erro em H0, a proporção de pares discordantes e a correlação intraclasse (CCI).
  2. **A menor melhora relevante**, uma **decisão de valor** (qual melhora vale a pena detectar), justificável pela literatura. Não é algo a estimar.
  3. **Convenções:** alfa de 0,05 bicaudal e poder de 80%.
- **Proposta (método):** **piloto interno** (Wittes & Brittain 1990, doi:10.1002/sim.4780090113).
  - Depois de um primeiro bloco de revisões, os parâmetros de incômodo são estimados com os dados reais e o tamanho final é recalculado.
  - A reestimação é **cega quanto ao efeito**: o script calcula só a proporção de pares discordantes e a CCI, sem mostrar a diferença entre H0 e H2. Xu & Yu 2013 (doi:10.1002/bimj.201100231) é um exemplo de estimação cega de parâmetros de incômodo para McNemar.
  - Os dados do piloto interno entram na análise final.
  - A meta de 76 pares do D-043 passa a ser **provisória** e é substituída por esse procedimento.
  - Tamanho e regras do bloco piloto: a propor e registrar.
- **Cálculo v0.3** (`Tamanho_Amostral/calculo_tamanho_v0.3.py`, SHA-256 `0988ae7be3eca8c8885a6a14e0352ce2b66e590bf33086beaf94e89ff200f380`): pares necessários, sem agrupamento, por menor melhora relevante R (redução relativa líquida dos pares com erro):

| R | p0 = 0,15 | p0 = 0,25 | p0 = 0,35 |
|---|---|---|---|
| 20% | 463 | 228 | 148 |
| 33% | 231 | 121 | 80 |
| 50% | 136 | 73 | 49 |

- **Âncora na literatura para R:** Buscemi 2006 (doi:10.1016/j.jclinepi.2005.11.010) mostra que a extração única teve 21,7% mais erros que a dupla. Ou seja, a dupla teve cerca de 18% menos erros. É o ganho do padrão que o SURE-QC quer aproximar.
- **Pendente:** o pesquisador escolhe R.

### D-047 — 2026-12-11 — Menor melhora relevante de 20%; rascunho dos critérios v1.1
- **Status:** ✅ decisão do pesquisador (R = 20%, 05:10, horário de Brasília). ⏳ O rascunho v1.1 aguarda aprovação.
- **Decisão do pesquisador:** a menor melhora relevante é uma **redução relativa líquida de 20%** dos pares com erro, ancorada no ganho da extração dupla (Buscemi 2006). Foi a recomendação do assistente.
- **Propostas operacionais do assistente** (incluídas no rascunho v1.1 e comunicadas ao pesquisador):
  1. **Tamanho de planejamento:** 268 pares, ou seja, 228 do cenário p0 = 0,25, multiplicados por 1,175 do efeito de desenho com CCI de 0,05. Serve **só** para marcar o momento da reestimação.
  2. **Reestimação única e cega** quando houver pelo menos 134 pares (metade do planejamento) **e** pelo menos 10 revisões de avaliação, o que ocorrer por último.
     - O script calcula só p0, ψ e CCI, sem a diferença entre H0 e H2.
     - Tamanho final = McNemar exato com ψ estimado e δ = 0,20 × p0 estimado, multiplicado pelo efeito de desenho estimado. Nunca é menor que os pares já incluídos.
  3. **Teste principal:** McNemar ajustado pelo agrupamento (Obuchowski 1998, Stat Med 17:1495, PMID 9695194).
  4. **Novas ampliações do E1:** recuo de um ano civil por vez, com a mesma semente e a nova ordem anexada, registrada antes de examinar candidatas.
  5. **Revisões pós-corte novas:** busca a cada 30 dias. As candidatas novas são examinadas **antes** da ordem pré-corte em curso, porque não podem estar no treinamento do modelo.
  6. **E5:** passa a dizer explicitamente que análises só no material suplementar não cumprem o critério, como já foi aplicado no D-038.
- **Rascunho:** `03_Evaluation_Extraction/Criterios_Selecao_Referencia_v1.1_RASCUNHO.md`, SHA-256 `324ff7652dc4cdfe0f82f1f6fce1b061095baa8439579fc3ca41aadece6847fd`. A semente continua a da v1.0.
- **Pendente:** aprovação da v1.1 pelo pesquisador. Até lá, nenhuma ampliação nova e nenhuma busca pós-corte nova. O lote 3 segue a ordem já fixada.

### D-048 — 2026-12-11 — Critérios v1.1 aprovados e congelados; lista completa de PDFs; forma de envio
- **Status:** ✅ decisão do pesquisador (05:16, horário de Brasília) + decisões operacionais do assistente, comunicadas (D-040)
- **Aprovação:** o pesquisador aprovou a v1.1 **com as 5 propostas** do D-047.
  - Congelada em `03_Evaluation_Extraction/Criterios_Selecao_Referencia_v1.1_CONGELADO.md`, SHA-256 `c12b3d6156888f2ad8869d588ac813fe0942c10cd8431c4825d747b16cb15470`.
  - Em relação ao rascunho, mudaram só a linha de status e a seção 7.
  - O rascunho e a v1.0 ficam guardados, somente leitura.
- **Pedido do pesquisador:** receber de uma vez a lista com todos os PDFs, em vez de lotes.
  - Feito: as **80 candidatas PEDIR-PDF** da ordem vigente (A61 a A539), incluindo as 20 do lote 3.
  - Links em ordem de código CD: `03_Evaluation_Extraction/Lista_completa_PDFs_para_download.txt`.
  - Correspondência com a ordem (privada): `Selecao_PRIVADO/13_lista_completa_ordem.md`, SHA-256 `ddea0022a7399750e07abdde7eee31e380ec9139de09359d1671fb6fdc8ef578`.
  - **Ressalva comunicada:** pela v1.1, novas ampliações do E1 só ocorrem quando a ordem vigente se esgotar. Pelo rendimento até agora, é provável que haja mais listas, uma por ano de ampliação, além das buscas pós-corte mensais.
- **Forma de envio (decisão operacional do assistente):** o pesquisador sugeriu uma pasta no Google Drive. O conector do Drive só entrega o PDF como texto ou base64 dentro da conversa. Isso (a) poria os números das revisões na tela, quebrando o mascaramento, e (b) não caberia na memória de trabalho.
  - Alternativa adotada: o pesquisador junta os PDFs numa pasta, compacta em .zip (em 2 ou 3 partes, se ficar grande) e envia na conversa, sem abrir.
- **Dúvida do pesquisador sobre o rumo do projeto** (seguir com o estudo confirmatório ou fazer uma revisão sistemática sozinho): registrada. O assistente apresenta as opções. Decisão pendente.

### D-049 — 2026-12-11 — Rumo do projeto: caminho 1 (estudo confirmatório); risco de perda dos arquivos
- **Status:** ✅ decisão do pesquisador (10:09, horário de Brasília) + ⚠️ risco identificado pelo assistente
- **Decisão:** **caminho 1**, o estudo confirmatório de validação do SURE-QC, sem prazo, conforme os critérios v1.1. Foram descartados os caminhos 2 (revisão sistemática sozinho, sem o protocolo) e 3 (etapas, com revisão aplicada em paralelo).
- **Risco identificado:** todo o projeto (log, critérios, scripts, PDFs e registros privados; cerca de 18 MB) existe **só** no contêiner desta sessão de nuvem, que é temporário e pode ser apagado depois de um período de inatividade. Não há git nem cópia de segurança.
  - Num projeto de meses, isso põe em risco o próprio registro datado de decisões que será apresentado ao periódico.
- **Medidas:**
  - (1) Cópia de segurança imediata: arquivo .zip de todo o projeto, enviado ao pesquisador.
  - (2) Proposta: repositório **privado** no GitHub, com um commit a cada entrada do log. As datas dos commits passam a corroborar, de forma independente, as datas das decisões.
  - O assistente não tem acesso autenticado ao GitHub neste contêiner. O pesquisador precisa criar o repositório vazio e informar o nome. Decisão pendente.

### D-050 — 2026-12-11 — Repositório privado no GitHub conectado; projeto passa a ter cópia durável
- **Status:** ✅ (repositório criado pelo pesquisador; organização pelo assistente, comunicada conforme o D-040)
- **Repositório:** privado, criado pelo pesquisador e conectado à sessão às 10:22 (horário de Brasília). O pesquisador já tinha enviado a cópia .zip do D-049, primeiro commit às 10h16.
- **Organização:**
  - O conteúdo do projeto foi movido para a raiz do repositório, com as mesmas pastas.
  - O caminho antigo `/home/user/SURE-QC` virou um link para o repositório, para os scripts continuarem funcionando.
  - As listas de entrada do pré-filtro, que estavam na área temporária, foram salvas em `Selecao_PRIVADO/entradas_prefiltro/` para permitir reprodução. O script `oa_titulo.py` foi salvo em `Referencia_PRIVADO/scripts/`.
- **Arquivos novos:**
  - `README.md`: descrição e aviso de mascaramento sobre as pastas privadas;
  - `CLAUDE.md`: regras do projeto para sessões futuras do assistente (mascaramento, log, transparência, sem prazo, documentos congelados e demais restrições), para que valham em qualquer sessão nova.
- **Rotina:** commit e push depois de cada entrada do log.
- **Limitação:** a data de um commit é gravada pela máquina que o faz. A prova formal de anterioridade continua sendo o registro no OSF, antes da extração das revisões de avaliação.

### D-051 — 2026-12-11 — Envio dos PDFs pelo repositório do GitHub
- **Status:** ✅ decisão operacional do assistente, a partir de uma pergunta do pesquisador (10:28, horário de Brasília). Comunicada conforme o D-040.
- **Pergunta do pesquisador:** se os PDFs enviados ao repositório privado ficam acessíveis ao assistente. **Sim:** o assistente baixa o repositório para o contêiner (git pull), sem passar o conteúdo pela conversa. Isso preserva o mascaramento e não ocupa a memória de trabalho. Esta via passa a ser a **preferida** para a transferência mascarada (D-030), no lugar do .zip na conversa (D-048).
- **Instruções:**
  - Enviar os PDFs **soltos**, sem .zip, numa pasta `entrada_pdfs/` pela página do repositório (Add file → Upload files).
  - O envio pelo navegador aceita até 100 arquivos por vez e até 25 MB por arquivo. Um .zip com os 80 PDFs provavelmente passaria desse limite.
  - Depois do envio, **não clicar** nos arquivos, porque o GitHub mostra uma prévia do PDF.
- **Processamento:** o assistente move os arquivos para `Referencia_PRIVADO/fontes_revisoes/`, como somente leitura e com hashes, e registra o recebimento.

### D-052 — 2026-12-11 — Avaliação crítica dos critérios v1.1, a pedido do pesquisador
- **Status:** ✅ avaliação feita pelo assistente (10:49, horário de Brasília). ⏳ Correções aguardam decisão do pesquisador.
- **Documento avaliado:** `Criterios_Selecao_Referencia_v1.1_CONGELADO.md`, a pedido do pesquisador: classificar os problemas, sem ampliar o escopo, e dizer se o documento basta para a próxima etapa.
- **Próxima etapa considerada:** retomar a seleção com os 80 PDFs e montar R das revisões de avaliação.
- **Problemas críticos que impedem a próxima etapa:**
  1. **Não há regra contra duplicidade de revisões e de ensaios.**
     - Evidência: a ampliação 1 já contém **duas versões anteriores (pub9 e pub10) da própria revisão de desenvolvimento** (CD010216, revisão "viva"). Elas foram excluídas na etapa 1 só porque não eram gratuitas no editor, e não por alguma regra. As ampliações por ano tornam outras versões e a sobreposição de ensaios entre revisões cada vez mais prováveis.
     - Consequência: o mesmo ensaio pode ser extraído duas vezes pelo pesquisador. A segunda extração H0 não é independente (memória), e os pares ficam duplicados.
  2. **O E4 não exige que o texto gratuito contenha o dado usado em R.**
     - A regra conta o ensaio como gratuito se alguma publicação dele for aberta. Mas a revisão Cochrane pode ter usado outro relatório ou dados não publicados.
     - Consequência: um "erro" é registrado em H0 e H2 que não é erro de extração. Isso classifica mal o desfecho principal e distorce p0, que define δ e o tamanho final.
- **Crítico, mas não impede a próxima etapa** (precisa ser resolvido antes da extração das revisões de avaliação): 3. a operacionalização do desfecho principal está incompleta.
  - Falta definir quem adjudica e quando, a tolerância para arredondamentos e conversões e o tratamento quando R está errado.
  - O D-019 só diz "sempre que possível sem identificação da camada". O D-043 adiou os detalhes para o plano de análise.
- **Necessário para a execução** (antes da extração das revisões de avaliação): 4. o D-026, item 3 (todas as chamadas da Camada 2 numa janela de 48 h), é incompatível com o D-045 (sem prazo) e com o D-047 (o piloto interno exige H2 do primeiro bloco antes de existir o restante). O SOP precisa ajustar isso.
- **Desejáveis:**
  - o tamanho é calculado pelo McNemar exato com efeito de desenho, mas a análise usa Obuchowski. É uma aproximação padrão; deve ser declarada;
  - o alvo de inferência é um único extrator;
  - a âncora de Buscemi é medida em itens de dado, e o desfecho do estudo é o par.
- **Opcionais:**
  - a "diferença relativa de 21,7%" de Buscemi pode significar 18% ou 22%, sem consequência para R = 20%;
  - p01 = 0,01 não aparece no cenário de planejamento;
  - o piloto contínuo do D-033 não é citado;
  - a expressão "desfechos críticos" convive com a regra de ordem do SoF.
- **Fora do escopo:** outros módulos, outros tipos de dado, ensaios cluster e crossover, múltiplos extratores e outros modelos.
- **Conclusão:** o documento **não basta** para retomar a seleção nem para montar R enquanto faltarem as regras dos itens 1 e 2. As correções mínimas exigem a v1.2, aprovada pelo pesquisador antes de examinar qualquer PDF novo. O download dos PDFs não está impedido.

### D-053 — 2026-12-11 — Continuidade, adjudicador externo e rascunho dos critérios v1.2
- **Status:** ✅ decisões do pesquisador (12:30, horário de Brasília). ⏳ A v1.2 aguarda aprovação.
- **Continuidade:** o pesquisador decidiu seguir com a pesquisa como está: caminho 1 (D-049), critérios v1.1, com as correções da v1.2.
  - A dúvida sobre o tamanho do projeto e sobre avaliar o próprio protocolo foi discutida. Foram apresentados o risco de viés de lealdade e as salvaguardas que o desenho já tem.
- **Adjudicador externo (resposta ao item 1.3 do D-052):** o pesquisador pretende convidar seu professor de metodologia para fazer a adjudicação das divergências **sem saber de qual camada veio cada número**.
  - O pesquisador só consegue apresentar o projeto ao professor **a partir de 01/02/2027**. A aceitação não está garantida.
  - A data **não é prazo** do projeto (D-045), apenas disponibilidade.
  - A adjudicação só é necessária depois da extração das revisões de avaliação, então a espera não atrasa as etapas atuais.
  - **Plano alternativo, se o professor não aceitar:** a definir antes da extração de avaliação. Esta é a pendência do item 1.3.
- **Rascunho v1.2** (`03_Evaluation_Extraction/Criterios_Selecao_Referencia_v1.2_RASCUNHO.md`, SHA-256 `cb668ecf6d6aea3133c4086e2f84a0a3bd35908f42a964fcf8249c07d267eabf`). Contém só os dois impedimentos reais do D-052:
  1. **Unicidade:**
     - cada revisão (número CD) entra uma vez, valendo a primeira versão na ordem; versões da revisão de desenvolvimento ficam de fora;
     - ensaios já extraídos pelo pesquisador saem das meta-análises-alvo seguintes antes do E4;
     - checagem de familiaridade antes de cada revisão.
  2. **E4:** o texto gratuito precisa conter o dado do desfecho-alvo usado em R. O assistente confere isso ao montar R, sem exibir números. Ensaios cujo dado veio de fonte indisponível saem da meta-análise-alvo, e o E4 é recontado.
  - As duas regras valem também para as revisões já selecionadas, antes de qualquer extração.
- **PDFs:** o pesquisador já baixou os 80 PDFs. O envio será pelo repositório (D-051). Nenhum PDF novo será examinado antes da aprovação da v1.2.

### D-054 — 2026-12-11 — Recebimento dos 80 PDFs e correção da etapa 1 da ampliação
- **Status:** ✅ registro de execução (12:50, horário de Brasília). A v1.2 continua aguardando aprovação; nenhum PDF novo foi examinado.
- **Recebimento:**
  - O pesquisador enviou os 80 PDFs pelo repositório em 4 commits, das 12:40 às 12:44: `19676be`, `c736c82`, `8e5e277` e `6bb293c`.
  - O envio pela interface web os colocou na raiz do repositório. O assistente os moveu com `git mv`, preservando o histórico, para `03_Evaluation_Extraction/Referencia_PRIVADO/fontes_revisoes/`.
  - Os arquivos ficaram somente leitura. Foram acrescentadas 80 linhas ao `SHA256SUMS.txt`, que passou a ter 96 linhas; a conferência das 96 deu OK.
- **Conferência de identidade, sem exame de conteúdo:**
  - Os 80 arquivos são PDF válidos (cabeçalho `%PDF-`).
  - O texto das duas primeiras páginas foi lido por programa, procurando **só** o DOI. Nos 80 arquivos, o DOI coincide com o código e a versão do link pedido.
  - Não há arquivo faltante, duplicado ou trocado. Nenhum número foi exibido.
- **Erro do assistente na etapa 1 da ampliação (D-036):**
  - O filtro de tipo usava só termos do título (`diagnos|accuracy|prognostic|tests? for|electroencephalograph|call to action|network meta`). Por isso, três registros que não são revisões de intervenção passaram como "segue" e entraram na lista de 80 PDFs:
    - **A222, CD014691.pub2:** *overview* de revisões Cochrane (dor lombar). A v1.1 exclui *overviews* expressamente.
    - **A279, CD015794.pub2:** síntese de evidência qualitativa (opiniões da comunidade sobre administração em massa de medicamentos). Não é revisão de intervenção, conforme a definição "Revisão" da v1.1.
    - **A473, ED000174:** editorial ("Virtual reality for stroke rehabilitation: time to rethink?…"; prefixo `.ed` do DOI). Não é revisão.
  - **Tratamento:** correção manual da etapa 1 pelas regras vigentes, a partir dos metadados (título e DOI), sem abrir os PDFs. Os três foram anotados como "excluído: tipo" no registro, cujo novo SHA-256 é `78e1730a5225478346b0e7491408a567042bba113f82e7d60790a049b35753e7`.
  - Os PDFs desses três ficam guardados, mas não são candidatos. Restam **77 PDFs** a examinar, na ordem sorteada, depois da aprovação da v1.2.
  - O pesquisador baixou exatamente o que foi pedido. O erro foi da lista, não do download.
- **Conferência manual das exclusões por tipo da etapa 1** (pendência do D-036):
  - O filtro excluiu 15 registros. Um deles, a A39, já tinha sido revertido no D-036.
  - Os outros 14 foram conferidos agora pelo título completo, e todos são de tipos excluídos: 4 de acurácia diagnóstica, 3 prognósticos, 6 de rede (1 deles com dados individuais) e 1 editorial.
  - Nenhuma exclusão indevida.
  - Também foram procurados termos de tipo nos títulos dos 94 registros com "segue": os únicos casos encontrados foram os três acima.
  - A conferência definitiva do tipo continua no exame de cada revisão, pelo E1.
- **Reprodutibilidade:** o código da etapa 1 não tinha sido salvo no repositório. Ele foi recuperado literalmente do registro da sessão e salvo com seus dados de entrada:
  - código: `Referencia_PRIVADO/scripts/etapa1_ampliacao_D036.py`, SHA-256 `04a8df819da528af8c6a3cff4a04ec94abdec3b3ff3a5223083e719521f50f5a`;
  - instantâneo do OpenAlex usado como entrada: `Selecao_PRIVADO/08b_openalex_instantaneo_2026-12-11.json`, SHA-256 `fd42dc66cfbb3d6da2f5d7a83bc00ed5a24168f0a10d4a2d7b87774430c4d848`.
  - Reexecutado, o código reproduz exatamente o registro original (SHA-256 `c4ea0b2a5103497b…`, D-036).
- **Não muda critérios:** a v1.1 já exclui esses tipos. Mudou só a execução: a etapa 1 de futuras ampliações também usa o prefixo do DOI e os termos *overview* e *qualitative*, e cada exclusão por tipo é conferida à mão (D-042).

### D-055 — 2026-12-11 — Critérios v1.2 aprovados e congelados
- **Status:** ✅ decisão do pesquisador ("Aprovo a v1.2, pode congelar e seguir"), registrada às 13:25, horário de Brasília.
- O rascunho aprovado é o do D-053, sem alterações. O SHA-256 `cb668ecf6d6aea3133c4086e2f84a0a3bd35908f42a964fcf8249c07d267eabf` foi conferido antes do congelamento.
- **Congelado em** `03_Evaluation_Extraction/Criterios_Selecao_Referencia_v1.2_CONGELADO.md` (somente leitura), SHA-256 `b8688b7ecd8989cdb91b04a801bf1671baf6ce038374054a52a9005129516062`.
  - Em relação ao rascunho, mudaram só duas linhas: o cabeçalho de versão e a linha de aprovação da seção 7.
  - Os arquivos da v1.0, da v1.1 e o rascunho da v1.2 continuam guardados, sem alteração.
- **Vigência:** a v1.2 substitui a v1.1 a partir de agora. Também se aplica, retroativamente, às revisões já selecionadas, antes de qualquer extração.

### D-056 — 2026-12-11 — Unicidade aplicada; correções do acesso (E5) na etapa 1 das duas janelas; lote 4
- **Status:** ✅ registro de execução (13:33, horário de Brasília). Nenhum PDF de revisão foi examinado.
- **1. Unicidade (v1.2), aplicada a todas as candidatas:**
  - Para comparar pelo número CD, os DOIs dos 231 registros da janela principal foram obtidos no OpenAlex (230) e no Europe PMC (1). Arquivo: `Selecao_PRIVADO/entradas_prefiltro/janela_principal_doi.tsv`, SHA-256 `a2768c264f16a89d05a110ea61b9b7483948e9fe049f0c13a40d24f2809b9ab1`. Script: `Referencia_PRIVADO/scripts/doi_por_pmid.py`, SHA-256 `a86548744a9133962c86e0983410f8e1c255b18402df9fbb0a573c967e592f8b`.
  - **Resultado:**
    - nenhuma das 80 revisões da lista completa repete outra, a revisão de desenvolvimento ou as duas já selecionadas;
    - as versões anteriores da CD010216 (A122, A177) já estavam excluídas e agora também o são por duplicidade;
    - a P144 é uma versão anterior da P142 (CD016275); já estava excluída e agora também o é por duplicidade;
    - os três casos do item 2 abaixo.
- **2. Erro de acesso na etapa 1 da ampliação (D-036):**
  - **O erro:** 19 registros que o OpenAlex não devolveu pela busca por PMID ficaram sem dados e foram excluídos como "não gratuitos". Isso é **falha de acesso convertida em exclusão**, o que contraria a regra do D-042 (posterior à etapa 1, mas vigente).
  - **Reconsulta pelo DOI** (PubMed para o DOI, OpenAlex para o acesso; script `Referencia_PRIVADO/scripts/oa_por_doi.py`, SHA-256 `67c01787ed1edd7c0681cf4c79f47fab6ec8b397fbe385e386fdf7eae49d7a2b`; resultado em `entradas_prefiltro/reconsulta_19_resultado.tsv`, SHA-256 `68bba069180b509055d8a02609d082013f781b7c4aee4b7510c76bd2ce26c84e`):
    - **11 protocolos:** o resumo começa com "This is a protocol", conferido à mão;
    - **5 revisões "green":** excluídas pelo E5, agora com base em dados;
    - **3 revisões gratuitas (bronze):** A337 (CD004143.pub6), A367 (CD005343.pub7) e A432 (CD015072.pub2). Todas têm versão posterior na janela principal (P158, P218 e P44), que vem antes na ordem sorteada e voltou a ser candidata no item 3. Por isso, são **excluídas por duplicidade** (v1.2). O pré-filtro v2.1 já tinha sido rodado nelas antes da checagem de duplicidade (`14_prefiltro_v2.1_reconsulta_saida.txt`, SHA-256 `c8699aff07f9a123ddba46db42f5d78abde5b1b9ea59b55b2079a0494c1795f0`), mas esse resultado não é usado.
- **3. Erro de instrumento no acesso da janela principal (D-028):**
  - **O erro:**
    - no D-028, o E5 da janela principal foi verificado pelo indicador de acesso aberto do Europe PMC, porque o caminho de acesso previsto na época era o XML do Europe PMC;
    - depois do D-030, o caminho passou a ser o download do PDF no site da Cochrane pelo pesquisador, e a ampliação (D-036) usou o OpenAlex (gold, hybrid, bronze ou diamond). Esse instrumento foi validado na prática: 90 de 90 PDFs pedidos foram baixados;
    - a janela principal **não foi refeita** com o novo instrumento.
  - **Consequência:** 37 revisões pós-corte, gratuitas no site do editor, ficaram excluídas, e justamente na janela prioritária do E1.
  - **Correção:** o E5 da janela principal foi refeito com o mesmo instrumento da ampliação (arquivo `entradas_prefiltro/janela_principal_37_gratuitas.tsv`, SHA-256 `12ac04a9d18a9bb573cb0f30d2826d76132f870a6dafea7cc15b3c75098a2aad`).
    - **4 excluídas por tipo**, pelo título completo, conferido à mão: P16 (prognóstico), P94 (rede, NMA), P100 (revisão de mapeamento) e P203 (overview).
    - **33 passaram pelo pré-filtro v2.1** (`15_prefiltro_v2.1_janela_principal_saida.txt`, SHA-256 `d16ec86bcfb0eec94534f83abd377adae8a31791f3b007a054badd62c366d1f3`): 31 PEDIR-PDF e 2 EXCLUI-E2. Na conferência manual, as duas exclusões caíram:
      - **P35:** o pré-filtro tomou "Two included trials also performed economic analyses" como o total de ensaios, mas a revisão inclui oito. **Novo tipo de erro do pré-filtro:** contagem de um subconjunto. A conferência manual (D-042) o pegou.
      - **P182:** dois ECR publicados mais ECR não publicados. Há dúvida, e na dúvida o PDF é pedido.
    - **Resultado:** 33 PDFs pedidos no **lote 4**.
  - **Não mudam:** as 7 revisões da janela principal que já seguiam (acesso aberto no PMC pelo Europe PMC).
  - **Efeito sobre a ampliação (D-035):** o acionamento da ampliação foi antecipado por esse erro. Como as candidatas da ampliação ficam depois na ordem sorteada, a correção não muda quais revisões vêm primeiro, e a ampliação continua válida.
- **Registros atualizados** (anotações "D-056" nas linhas afetadas, sem apagar o status anterior):
  - `03_triagem_etapa1.md`: 38 linhas, novo SHA-256 `f8bda576fc72a81c61546c2fa9a81d394d86c812ef0c13637c070eb19dbc3693`;
  - `09_ampliacao_etapa1.md`: 19 linhas, novo SHA-256 `3fa55227b93ddcca155568455c4b3696c1d6d1602c7b1f771bb99d3a462f2596`.
- **Lote 4** (transferência mascarada, D-030):
  - 33 links em ordem de código CD: `03_Evaluation_Extraction/Lote4_janela_principal_links.txt`, SHA-256 `c3a43d28c91160b752e5fb00a45921bf6731bf5a3758a577f0ce24535a20f935`;
  - ordem sorteada (privado): `Selecao_PRIVADO/16_lote4_ordem.md`, SHA-256 `65ba5f20341d8969b7e0a5fb4f806a5d8100b97b8f076cc63a09c9eacf9f0736`;
  - script: `Referencia_PRIVADO/scripts/links_lote4_D056.py`, SHA-256 `466a47dd218f9f71cc95f8e70f64c7c64e133b49e59d1389ebe231dc7562a0a0`.
- **Ordem de exame:** a seleção segue a ordem sorteada (procedimento, item 2), e as candidatas da janela principal vêm antes das da ampliação. O exame começa pelos 33 do lote 4 e continua com os 77 já recebidos. Total: **110 PDFs**.
- **Pendência identificada (não afeta o lote 4):** a operacionalização do E5 para revisões não é a mesma nas duas janelas.
  - Na janela principal, foram aceitas revisões com cópia aberta no PMC, mesmo quando o OpenAlex dava "green".
  - Na ampliação, todo "green" foi excluído.
  - O assistente vai propor ao pesquisador uma regra única antes de chegar às candidatas da ampliação.

### D-057 — 2026-12-11 — Recebimento do lote 4
- **Status:** ✅ registro de execução (14:01, horário de Brasília).
- O pesquisador enviou os 33 PDFs do lote 4 pelo repositório às 13:59 e 14:00 (commits `fda0ded` e `f08b07f`).
- **Conferência de identidade, sem exame de conteúdo:**
  - os 33 são PDF válidos;
  - o DOI das duas primeiras páginas, lido por programa sem exibir nada além dele, coincide com o código e a versão pedidos nos 33;
  - não há arquivo faltante, extra ou trocado.
- **Arquivamento:**
  - os PDFs foram movidos com `git mv` para `Referencia_PRIVADO/fontes_revisoes/`, somente leitura;
  - foram acrescentadas 33 linhas ao `SHA256SUMS.txt`, que passou a ter 129 linhas; a conferência das 129 deu OK.
- **Próximo passo:** exame na ordem sorteada (v1.2, procedimento, item 2), começando pelas 33 revisões da janela principal e seguindo para as 77 da ampliação.

### D-058 — 2026-12-11 — Regra operacional do E5 por meta-análise, fixada antes do exame do lote 4
- **Status:** ✅ regra operacional do assistente (14:04, horário de Brasília). Detalha o E5 da v1.2 sem alterar o texto. Foi fixada antes de examinar a meta-análise de qualquer revisão do lote 4 ou da ampliação restante.
- **Motivo:** nas revisões no formato novo da Cochrane, todas as análises ficam no material suplementar, mas alguns gráficos de floresta, em geral dos desfechos principais, aparecem no corpo do PDF como figuras com texto legível ("Study or Subgroup").
  - O E5 da v1.2 exige o acesso aos "gráficos de floresta **da meta-análise-alvo**".
  - O D-038 tratou "análises no material suplementar" como reprovação no E5. **Isso estava impreciso:** a CD015538 (A45, lote 2) foi excluída com esse motivo, mas o PDF dela traz 4 gráficos de floresta legíveis.
- **Regra:** o acesso ao gráfico de floresta com dados por ensaio **no PDF** passa a ser o **4º requisito** na escolha da meta-análise-alvo (D-031), ao lado de:
  - 3 ou mais ECR de grupos paralelos;
  - desfecho dicotômico ou contínuo;
  - 3 ou mais ensaios gratuitos.
- **Aplicação:** percorrem-se os desfechos do SoF na ordem e fica a primeira meta-análise que cumpre os quatro requisitos. É o mesmo tratamento já dado ao E4 (D-031, D-038), que também é um critério de viabilidade, sem relação com os valores dos dados.
- **Reprovação no E5:** a revisão reprova quando nenhuma meta-análise que cumpra os demais requisitos tem gráfico de floresta legível no PDF.
- **Gráficos só em imagem:** um gráfico de floresta só em imagem, sem texto, conta como acessível se for legível em alta resolução. Nesse caso, R é lido duas vezes, de forma independente. Na triagem do lote 4 não houve nenhum caso assim: todas as figuras de floresta encontradas têm texto.
- **Retroatividade:**
  - a CD015538 (A45) será reexaminada com esta regra antes de seguir a ordem;
  - as demais exclusões do lote 2 não dependem disso: foram por E2 ou E4, ou por revisões sem nenhum gráfico de floresta no PDF.
- **Triagem já feita no lote 4** (`Selecao_PRIVADO/17_triagem_e5_lote4.tsv`; script `Referencia_PRIVADO/scripts/triagem_e5_tipo.py`): 14 das 33 revisões não têm **nenhum** gráfico de floresta no PDF. Foi conferido à mão para cada uma:
  - zero blocos "Study or Subgroup";
  - nenhuma figura de floresta na lista de figuras;
  - presença de "Supplementary material … Analyses".
  - **Reprovam no E5:** P1, P4, P35, P38, P39, P41, P54, P63, P64, P79, P91, P108, P155 e P175.
  - As outras 19 seguem para o exame completo.

### D-059 — 2026-12-11 — Ferramenta de exame das revisões (versão 1)
- **Status:** ✅ registro (14:08, horário de Brasília).
- **Script:** `Referencia_PRIVADO/scripts/exame_ma.py`, SHA-256 `8e007aee5372aa6f8cb02d0a9d9474a4f5dab580a2ba27069622c1552abe5544`. Saídas em `Referencia_PRIVADO/exame/` (JSON e TXT por revisão), privadas.
- **O que faz, para cada revisão,** sem exibir números de resultado (dígitos mascarados, exceto contagens de estudos):
  - lista as tabelas *Summary of findings* com o número de estudos por desfecho;
  - lista os gráficos de floresta legíveis no PDF, com legenda, medida e nome dos estudos;
  - localiza as referências de cada estudo:
    - no formato novo, pelas citações numeradas;
    - no formato antigo, pela seção "References to studies included";
  - consulta o acesso de cada referência no OpenAlex (D-034) pelo DOI ou pelo PMID. Quando a referência não tem nenhum dos dois, busca pelo título, aceitando a correspondência só com semelhança de pelo menos 0,6;
  - marca cada ensaio como gratuito (L), fechado (F) ou não resolvido (?);
  - sinaliza menções a desenho cluster ou crossover perto do nome do estudo;
  - sinaliza os temas excluídos (TEA, Graves).
- **Uso na decisão:**
  - a ferramenta só organiza as evidências; a escolha da meta-análise-alvo segue o D-031 com o 4º requisito do D-058 e é feita pelo assistente lendo as saídas;
  - **toda exclusão é conferida à mão** (D-042);
  - todo ensaio "?" que possa mudar a decisão é resolvido à mão antes de decidir.
- **Calibração:** testada na CD004631 e na CD015072. Três correções foram feitas antes de qualquer decisão: ordem das referências no texto bruto, nomes de estudo por sigla (como KEYNOTE-522) e referências sem DOI.

### D-060 — 2026-12-11 — Incidente de mascaramento na conferência da CD007912
- **Status:** ⚠️ incidente com medida corretiva (14:37, horário de Brasília). Erro do assistente.
- **O que aconteceu:** ao conferir a estrutura de subgrupos da CD007912 (P113; análises 1.1, 1.2 e 1.5), um comando mascarou só as sequências de 2 ou mais dígitos, e não todos os dígitos, como exige a regra. Apareceram na saída da ferramenta, que fica visível na transcrição da sessão:
  - os números de eventos dos dois braços do ensaio **Krauß 2014** no subgrupo 1.5.1 (retiradas do estudo, exercício contra controle de atenção), o único ensaio desse subgrupo;
  - a parte inteira das estimativas e dos IC dos subtotais dos subgrupos das análises 1.1, 1.2 e 1.5;
  - a parte inteira do teste de diferença entre subgrupos da análise 1.1.
- **Alcance:** só um ensaio teve dado por braço exposto (Krauß 2014, retiradas). Os subtotais são estimativas combinadas e não são extraídos pelo pesquisador. Não se sabe se o pesquisador viu a saída. Ele foi avisado na mensagem seguinte e orientado a não abrir as saídas das ferramentas.
- **Medida conservadora** (pode ser revertida pelo pesquisador antes da extração): o par **Krauß 2014 × retiradas** sai da avaliação. A MA-alvo 2 da CD007912 fica com 3 ensaios gratuitos (French 2013, Thompson 2020 e Weber 2024), margem mínima. O par Krauß 2014 × dor (MA-alvo 1) continua.
- **Mudança de procedimento:** toda saída que leia `texto_pdf/`, `exame/` ou os arquivos privados passa por máscara de **todos** os dígitos (`sed 's/[0-9]/#/g'`). Máscaras parciais estão proibidas. Contagens de estudos só aparecem pelas ferramentas já registradas (D-059).
- **Registro por transparência:** nesta mesma etapa, uma consulta ao PubMed exibiu os resumos de 2 artigos de ensaios (a análise conjunta EORTC 55971/CHORUS e o SCORPION) com os resultados publicados pelos próprios autores. Não são números da referência Cochrane, e a fonte é a mesma que o pesquisador vai ler na extração.

### D-061 — 2026-12-11 — Correção da ferramenta de exame e reprocessamento
- **Status:** ✅ correção (14:38, horário de Brasília). Erro do assistente, sem efeito em decisões.
- **O erro:** a última alteração em `exame_ma.py` (aceitar referências que começam com minúscula, como "van Hoogenhuijze") introduziu um erro de sintaxe (aspas na expressão regular). O reprocessamento em segundo plano falhou em 11 revisões. A falha só gravou a mensagem de erro no TXT; os JSON anteriores, gerados pela versão correta anterior, não foram sobrescritos.
- **Correção:** aspas corrigidas. As 20 revisões já examinadas foram reprocessadas, todas sem erro.
- **Comparação, gráfico a gráfico, com a versão anterior** (n e ensaios gratuitos):
  - só a CD007912 mudou: van Baar passou a gratuito, mas está no subgrupo 1.1.3 (SoF 3), fora da MA-alvo; a decisão não muda;
  - a CD004631 (P26) e a CD004152 (P62) deram JSON idêntico: as exclusões ficam reconfirmadas, como pedia a pendência da correção das referências com minúscula.
- **Versão atual da ferramenta:** `Referencia_PRIVADO/scripts/exame_ma.py`, SHA-256 `b4d815cdb88197ec2e02eae2c990c658d88732043c05408b580a34b931eb7e94`. Mudanças desde a versão 1 do D-059 (`8e007aee…`):
  - leitura de gráficos longos (até 450 linhas, parando no próximo gráfico, na legenda da análise ou na próxima figura), porque gráficos grandes eram cortados em 80 linhas;
  - nomes com letra de nota no fim ("Ahn 2012a") buscados também sem a letra;
  - texto da referência guardado com até 400 caracteres, em vez de 150, para a busca por título;
  - referências que começam com minúscula;
  - correção das aspas.
- **Efeito conhecido:** a leitura às vezes passa do fim do gráfico e captura "estudos" falsos, como títulos de seção. Por isso toda decisão é tomada na leitura manual das saídas.

### D-062 — 2026-12-11 — Convenções de leitura da v1.2 usadas no exame
- **Status:** ✅ regra operacional do assistente (14:39, horário de Brasília). Não altera o texto congelado da v1.2: registra como o assistente leu casos que o texto não detalha. O pesquisador pode revisar qualquer item; uma mudança de leitura vale para todas as revisões, inclusive as já examinadas.
- **1. Quase-ECR:** não contam para os 3 ECR do E2 ("ensaios randomizados"). Se estiverem na MA-alvo e forem gratuitos, podem gerar pares; o desenho é conferido na montagem de R.
- **2. O que não é texto completo (E4 a):**
  - resumo de congresso;
  - registro de ensaio (ClinicalTrials.gov, EU-CTR) e comunicado de empresa;
  - artigo de protocolo publicado antes dos resultados (não pode conter o dado: aplicação antecipada do E4 b, só quando é evidente pela própria referência).
- **3. Ensaio sem DOI nem PMID** e ausente do OpenAlex e do PMC também na busca por título: não gratuito pelo instrumento do D-034. Não é falha de acesso: é resultado negativo do instrumento.
- **4. Subgrupos por comparação sem total geral:** quando o gráfico só tem subtotais (a revisão não combinou as comparações) e o SoF é por comparação, a meta-análise é o subtotal da comparação do SoF. O "total geral" do D-031 é aplicado no nível em que a revisão combinou os dados. Usado na CD007912.
- **5. Desfecho não combinado:** gráfico sem estimativa combinada ("Not pooled" no SoF, sem coluna de peso) não é meta-análise e não serve como MA-alvo (E2 pede uma meta-análise). Usado na CD010277.
- **6. E3 pelo tipo de dado por ensaio no gráfico:**
  - dicotômico = eventos e N por braço;
  - contínuo = média, DP e N por braço, inclusive em escala transformada (por exemplo, log);
  - **variância inversa genérica** (log[RR], log[RoM], log[HR], MD ou SMD com EP por ensaio) fica fora, porque é estimativa por ensaio, como os "tempo até o evento" e "estimativas ajustadas" que a v1.2 deixa para ciclos seguintes.
  - **Efeitos:** CD005343 (sobrevida em HR), CD015538 (A45) e a MA-alvo 2 da CD005305 (SGRQ em MD com EP) saem. As MA-alvo de todas as elegíveis do lote 4 foram conferidas pelo cabeçalho do gráfico e são eventos/N ou média/DP/N. CD012023 e CD014889 serão conferidas na montagem de R.
- **7. Braços do mesmo ensaio** (linhas a/b/c) contam como 1 ensaio no E2 e no E4. Ensaios por conglomerados e crossover saem da MA-alvo antes da contagem (D-031).

### D-063 — 2026-12-11 — Resultado do exame do lote 4 (janela principal) e reexame da A45
- **Status:** ✅ registro de execução (14:40, horário de Brasília). Registro privado por revisão: `Selecao_PRIVADO/18_exame_lote4_e_ampliacao.md`, SHA-256 `6d27d44c8291a90415e7b7bdd6487f3f732c1183e6d0232b6c7f333ff601be8e`.
- **Lote 4, 33 revisões:**
  - **14 excluídas por E5**, sem nenhum gráfico de floresta no PDF (D-058);
  - **9 excluídas no exame:** P26, P50, P62, P130, P138, P158, P182, P192 e P222 (E2, E4 ou ambos; motivos no registro privado);
  - **9 elegíveis:** P44, P45, P46, P53, P66, P113, P120, P121 e P163;
  - **1 elegível provisória:** P218. As 2 MA-alvo dependem de 2 ensaios cujo único texto gratuito é uma análise conjunta de dados individuais e uma carta. É provável que esses textos não tragam o dado (E4 b). Se cair na montagem de R, segue-se a ordem do SoF; se nada sobrar, a revisão é excluída.
- **A45 (CD015538), reexame do D-058:** continua excluída, agora pelo motivo correto (E2/E3). O PDF tem 4 gráficos legíveis, mas as meta-análises com 3 ou mais ECR estão em variância inversa genérica (D-062, item 6).
- **Ajustes:** CD007912, menos 1 par (D-060); CD005305, sem MA-alvo 2 (D-062, item 6).
- **Unicidade de ensaios:** nenhum nome de ensaio gratuito se repete entre as 10 revisões do lote 4 com MA-alvo. A conferência por DOI ou registro com a CD012023 e a CD014889 fica para a montagem de R.
- **Pares** (1 ensaio gratuito × 1 desfecho), ainda sujeitos ao E4 (b)/(c) na montagem de R:
  - lote 4, elegíveis: **67 pares** em 9 revisões;
  - P218, provisória: 6 pares;
  - já selecionadas antes (CD012023 e CD014889): 9 pares;
  - **acumulado: 76 pares em 11 revisões**, ou 82 em 12 com a provisória.
  - Referência do plano: 268 pares; piloto interno com pelo menos 134 pares e 10 revisões.
- **Próximo passo:** as 77 revisões da ampliação, na ordem sorteada. Antes, o pesquisador decide a regra única do E5 para revisões (pendência do D-056).
  - **Fatos levantados para a decisão:**
    - das 9 revisões da janela principal aceitas em 2026-12-11 pela cópia aberta no PMC, o OpenAlex dá "green" para 7, "hybrid" para 1 e "bronze" para 1 (a CD012023);
    - as 7 "green" são a revisão de desenvolvimento (CD010216) e 6 revisões já excluídas por E2 ou E4;
    - na ampliação, 251 revisões "green" que não são protocolo foram excluídas pelo E5.
