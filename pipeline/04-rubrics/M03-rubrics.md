# M03 — Rubricas de Avaliação: Validação de Dados com Pydantic e Controle de Status HTTP

**Módulo:** M03 — Validação de Dados com Pydantic e Controle de Status HTTP  
**Objetivos avaliados:** M03-LO01, M03-LO02, M03-LO03, M03-LO04

---

## Rubrica 1 — Exercício 1: Primeiro Modelo Pydantic (M03-LO01)

**Tipo:** Prático com perguntas de observação  
**Pontuação máxima:** 16 pontos

| Critério | Pontos |
|---|---|
| Modelo `TarefaCreate` criado corretamente com os quatro campos | 4 |
| Pergunta a — observa resposta 201 com `descricao: null` e `concluida: false` | 3 |
| Pergunta b — identifica que `titulo` é obrigatório e explica o 422 | 3 |
| Pergunta c — identifica falha de coerção de tipo em `prioridade` | 3 |
| Pergunta d — observa e descreve o comportamento de coerção booleana | 3 |

**Nível de compreensão para pergunta d:** Alunos que experimentam com `"true"`, `"True"`, `"1"` e descrevem o comportamento de coerção do Pydantic demonstram curiosidade e investigação além do esperado.

---

## Rubrica 2 — Exercício 2: Validações com Field (M03-LO02)

**Tipo:** Prático com observação de resultados  
**Pontuação máxima:** 12 pontos

| Critério | Pontos |
|---|---|
| Modelo atualizado com `Field` corretamente | 4 |
| Pergunta a — identifica que falhou por `min_length=3` e título tem 2 chars | 4 |
| Pergunta b — identifica que falhou por `le=5` (prioridade 6 > 5) | 4 |

---

## Rubrica 3 — Exercício 3: Validador Customizado (M03-LO02)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| `@field_validator` implementado corretamente (verifica dígitos, strip+title) | 5 |
| Pergunta a — resposta correta e observa o efeito do `.title()` | 4 |
| Pergunta b — erro 422 identificado com mensagem correta | 3 |
| Pergunta c — explica o efeito de `.strip().title()` no retorno | 3 |

---

## Rubrica 4 — Exercício 4: Controle de Status HTTP (M03-LO03)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Endpoint implementado corretamente com `response: Response` | 5 |
| Pergunta a — observa que retorna 201 na primeira chamada | 2 |
| Pergunta b — observa que retorna 200 na segunda e descreve a mensagem | 3 |
| Pergunta c — explica corretamente a diferença entre status estático (decorator) e dinâmico (Response) | 5 |

**Critério completo para pergunta c:** Aluno deve mencionar que o decorator define o valor padrão estático, enquanto a injeção do objeto `Response` permite alterar o código baseado em lógica de negócio. Respostas que apenas dizem "um é estático e outro é dinâmico" sem explicar o mecanismo recebem no máximo 3 pontos.

---

## Rubrica 5 — Exercício 5: Respostas de Erro Estruturadas (M03-LO04)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 18 pontos

| Critério | Pontos |
|---|---|
| Endpoint DELETE implementado corretamente com `JSONResponse` e `204` | 5 |
| Pergunta a — diferença entre `JSONResponse` e `HTTPException` explicada corretamente | 5 |
| Pergunta b — explica que 204 não deve ter corpo de resposta | 4 |
| Pergunta c — observa o comportamento ao retornar corpo em endpoint 204 | 4 |

**Critério para pergunta a (completo):**
- Menciona que `HTTPException` usa schema `{"detail": "..."}`: 2 pontos.
- Menciona que `JSONResponse` permite estrutura personalizada: 3 pontos adicionais.

---

## Rubrica 6 — Exercício 6: Model Validator entre Campos (M03-LO02)

**Tipo:** Desafio (opcional)  
**Pontuação máxima:** 10 pontos (bônus)

| Critério | Pontos |
|---|---|
| Modelo `ReservaCreate` criado com todos os campos e validações `Field` | 3 |
| `@model_validator(mode="after")` implementado corretamente | 4 |
| Comparação de datas com `datetime.date.fromisoformat()` funciona | 3 |

## Rubrica 7 — Exercício 7: Integração Validação + CRUD em Memória (M03-LO01, M03-LO04)

**Tipo:** Prático (hands-on)  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Endpoint POST com validação Pydantic e persistência em dicionário | 5 |
| Endpoint GET com `HTTPException(404)` para recurso não encontrado | 4 |
| Endpoint DELETE com `204` no sucesso e `404` se não existir | 6 |

---

## Rubrica 6 — Exercício 6: Model Validator entre Campos (M03-LO02)

**Tipo:** Desafio (opcional)  
**Pontuação máxima:** 10 pontos (bônus)

| Critério | Pontos |
|---|---|
| Modelo `ReservaCreate` criado com todos os campos e validações `Field` | 3 |
| `@model_validator(mode="after")` implementado corretamente | 4 |
| Comparação de datas com `datetime.date.fromisoformat()` funciona | 3 |

## Rubrica 7 — Exercício 7: Integração Validação + CRUD em Memória (M03-LO01, M03-LO04)

**Tipo:** Prático (hands-on)  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Endpoint POST com validação Pydantic e persistência em dicionário | 5 |
| Endpoint GET com `HTTPException(404)` para recurso não encontrado | 4 |
| Endpoint DELETE com `204` no sucesso e `404` se não existir | 6 |

---

## Pontuação Total do Módulo M03

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 16 |
| Exercício 2 | 12 |
| Exercício 3 | 15 |
| Exercício 4 | 15 |
| Exercício 5 | 18 |
| Exercício 6 (desafio) | 10 (bônus) |
| Exercício 7 | 15 |
| **Total** | **101** (+10 bônus) |

**Escala de conceitos:**
- 68–76 pontos (89–100%): Excelente
- 53–67 pontos (70–88%): Satisfatório
- 38–52 pontos (50–69%): Precisa melhorar
- Abaixo de 38 (< 50%): Insuficiente
