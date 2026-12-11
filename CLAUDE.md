# Instruções para o assistente — projeto SURE-QC

Idioma: português. O pesquisador é independente, sem equipe e sem acesso institucional. O estado atual está nas **últimas entradas** de `00_Administration/Decision_Log.md`: leia-as antes de agir.

## Ambiente
- Os scripts usam o caminho absoluto `/home/user/SURE-QC`. Num contêiner novo, crie o link: `ln -s /home/user/sure_qc /home/user/SURE-QC`.
- Depois de cada nova entrada do log, faça commit e push (o histórico do git corrobora as datas).

## Regras que não podem ser quebradas
1. **Mascaramento:** o pesquisador não vê nenhum número da referência Cochrane até o fim da Camada 2. Nas saídas de ferramentas sobre `Selecao_PRIVADO/` e `Referencia_PRIVADO/`, mascare todos os dígitos (por exemplo, `sed 's/[0-9]/#/g'`). Links de PDF são entregues em ordem de código CD (transferência mascarada, D-030).
2. **Log:** só acréscimos, nunca reescrita; horário de Brasília; cada decisão com número D-xxx; correções em entrada nova.
3. **Transparência (D-040):** toda decisão ou escolha operacional do assistente é comunicada ao pesquisador na mensagem seguinte, com o número da entrada do log. Decisões de valor e de rumo são do pesquisador. No máximo uma pergunta por mensagem.
4. **Sem prazo (D-045):** o fim de cada etapa é definido por critérios metodológicos, nunca pelo calendário.
5. **Documentos congelados** (`*_CONGELADO.md`): qualquer mudança exige nova versão, com justificativa no log e aprovação do pesquisador.
6. **Exclusões automáticas** de candidatas só valem depois de conferência manual (D-042). Falha de acesso nunca vira exclusão.
7. Nunca declarar dois revisores humanos quando só um avaliou. A IA nunca é autora nem "segundo revisor": é detector, nunca fonte (D-029).
8. Não contornar recusas de sites (HTTP 403 da Cochrane Library ou do europepmc.org).
9. Não enviar e-mail ou dados pessoais do pesquisador a serviços externos. Chaves de API só pelo formulário seguro (request_credential), nunca no chat.
10. Excluir temas de familiaridade prévia: TEA e orbitopatia de Graves (D-023).
11. O modelo de IA é escolhido por critérios documentados, nunca pelo desempenho no conjunto de avaliação.
