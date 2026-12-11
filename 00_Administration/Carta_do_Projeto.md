# SURE-QC — Carta do projeto

> **Documento-âncora.** Leia antes de qualquer decisão. Toda proposta (do pesquisador ou do assistente) deve ser conferida contra esta carta. Alterações só por decisão registrada no `Decision_Log.md`.
> **Versão:** 1.0 · **Data:** 2026-12-10 (BRT) · **Origem:** D-018

---

## 1. Objetivo principal (nas palavras do pesquisador)

> **"Eu não quero fazer mais um estudo sobre IA versus humano. Eu quero desenvolver e avaliar um protocolo que permita a um pesquisador sem equipe conduzir uma revisão sistemática inteira sozinho, aproximando-se do rigor da condução em dupla, e medir o quanto ele se aproxima."**
> — Pedro Lucas, 2026-12-10

## 2. O que o SURE-QC é

- Um **protocolo operacional de condução** (manual/SOP) que cobre **todas as etapas** de uma revisão sistemática.
- Desenhado para a **restrição absoluta**: nunca há um segundo revisor humano.
- Construído para cumprir as **funções que a Cochrane atribui à duplicidade** (MECIR C39, C46 e C53; Handbook, cap. 4):
  - F1, detecção de erros;
  - F2, correção de vieses de uma única pessoa;
  - F3, calibração dos critérios.
- Avaliado empiricamente pela **distância medida** até a condução em dupla, sem alegação de equivalência (D-015).

## 3. O que o SURE-QC não é

- ❌ Não é um estudo de "IA versus humano".
- ❌ Não é um benchmark de modelos de linguagem.
- ❌ Não é um estudo comparativo de abordagens para uma única tarefa (como o SWAR de Devane 2026).
- ❌ Não depende de IA: a IA é **um componente entre vários**, substituível e removível. O protocolo precisa funcionar, com desempenho medido, também sem ela.
- ❌ Não substitui o Cochrane Handbook nem o PRISMA. Opera dentro deles.

## 4. Relação com a literatura

| Tipo de estudo | Papel no SURE-QC |
|---|---|
| Estudos de componentes (Devane 2026, Gartlehner 2025, Andersen 2025, Fontelo 2026, Buscemi 2006, Gøtzsche 2007 etc.) | **Base de evidência** que fundamenta cada mecanismo do protocolo |
| Normas (MECIR, Handbook, PRISMA, RAISE) | **Referencial** que define o que o protocolo precisa cumprir |
| Frameworks conceituais de IA em revisões (Shen 2025 etc.) | Trabalhos relacionados, com escopo diferente: não são voltados ao revisor único e não foram validados |

## 5. Lógica da avaliação

- **Objeto avaliado:** o protocolo (o conjunto de mecanismos com suas regras), não uma ferramenta.
- **Comparações:**
  - *Benefício*: condução individual sem o protocolo × condução individual com o protocolo.
  - *Distância*: condução individual com o protocolo × referência em dupla.
- **Avaliação em camadas** (D-019): mede quanto cada grupo de mecanismos acrescenta, incluindo os mecanismos sem IA, e atribui cada erro corrigido ao mecanismo que o detectou.

## 6. Perguntas de controle (aplicar a toda proposta)

1. Isto ajuda um pesquisador **sem equipe** a conduzir **a revisão inteira**?
2. Isto cumpre alguma das funções F1, F2 ou F3? Qual?
3. Se a IA for removida, a proposta ainda faz sentido? Se não, a IA virou o centro e é preciso corrigir o rumo.
4. Isto permite **medir a distância** até a dupla?
5. Isto respeita o mascaramento e o registro prospectivo?

Se a resposta à pergunta 1 ou à pergunta 3 for "não", a proposta está fora do escopo.
