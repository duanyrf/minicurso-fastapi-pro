# M06 — Rubricas de Avaliação: Paginação de Resultados

**Módulo:** M06 — Paginação de Resultados  
**Objetivos avaliados:** M06-LO01, M06-LO02, M06-LO03, M06-LO04

---

## Rubrica 1 — Exercício 1: Paginação Manual com OFFSET e LIMIT (M06-LO01)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 20 pontos

| Critério | Pontos |
|---|---|
| Endpoint implementado corretamente com `offset` e `limit` como query params | 5 |
| Popula o banco com pelo menos 25 produtos | 2 |
| Pergunta b — confirma 10 produtos na primeira página | 3 |
| Pergunta c — identifica os produtos corretos na segunda página | 3 |
| Pergunta d — identifica o 422 por violação do `le=100` | 3 |
| Pergunta e — calcula corretamente `pagina_atual=3` e `total_paginas=3` | 4 |

---

## Rubrica 2 — Exercício 2: fastapi-pagination com Page (M06-LO02)

**Tipo:** Prático com perguntas comparativas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Biblioteca instalada e endpoint `Page` funcionando | 4 |
| Pergunta a — lista os 5 campos da resposta `Page` corretamente | 4 |
| Pergunta b — observa os itens corretos na página 3 | 3 |
| Pergunta c — compara a redução de código entre os dois exercícios | 2 |
| Pergunta d — calcula `pages = 5` corretamente | 2 |

---

## Rubrica 3 — Exercício 3: Paginação por Cursor (M06-LO03)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Endpoint `CursorPage` implementado com `order_by` | 4 |
| Pergunta a — identifica os campos `items`, `next_page`, `previous_page` | 3 |
| Pergunta b — navega corretamente usando o cursor | 3 |
| Pergunta c — identifica `next_page = null` como fim da lista | 2 |
| Pergunta d — explica que cursor-based não permite navegação direta por página | 3 |

---

## Rubrica 4 — Exercício 4: Paginação com Filtros (M06-LO02, M06-LO04)

**Tipo:** Prático  
**Pontuação máxima:** 10 pontos

| Critério | Pontos |
|---|---|
| Endpoint com filtros `nome` e `ativo` combinado com `Page` funcionando | 5 |
| Testa os três cenários (a, b, c) e descreve os resultados corretamente | 5 |

---

## Rubrica 5 — Exercício 5: Análise Comparativa (M06-LO04)

**Tipo:** Dissertativo  
**Pontuação máxima:** 20 pontos

| Pergunta | Critério | Pontos |
|---|---|---|
| a (feed social) | Escolhe cursor-based E justifica com performance + consistência em dados mutáveis | 8 |
| b (relatórios) | Escolhe Page/offset E justifica com navegação direta + estabilidade do conjunto | 6 |
| c (dois problemas) | Identifica corretamente performance O(N) E inconsistência em dados mutáveis | 6 |

**Critério de excelência para pergunta a:** Aluno que menciona especificamente `O(1) vs O(N)` com índice no campo de ordenação demonstra compreensão técnica profunda — merecem pontuação máxima mais feedback positivo.

---

## Pontuação Total do Módulo M06

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 20 |
| Exercício 2 | 15 |
| Exercício 3 | 15 |
| Exercício 4 | 10 |
| Exercício 5 | 20 |
| **Total** | **80** |

**Escala de conceitos:**
- 72–80 pontos (89–100%): Excelente
- 56–71 pontos (70–88%): Satisfatório
- 40–55 pontos (50–69%): Precisa melhorar
- Abaixo de 40 (< 50%): Insuficiente
