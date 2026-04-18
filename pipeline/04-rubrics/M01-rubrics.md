# M01 — Rubricas de Avaliação: Fundamentos de APIs Web Backend e REST

**Módulo:** M01 — Fundamentos de APIs Web Backend e REST  
**Objetivos avaliados:** M01-LO01, M01-LO02, M01-LO03

---

## Rubrica 1 — Exercício 1: Identificação de Métodos HTTP (M01-LO01)

**Tipo:** Múltipla escolha (5 questões)  
**Pontuação máxima:** 5 pontos (1 ponto por questão correta)

**Gabarito:**
- a) B (GET)
- b) C (PATCH)
- c) C (POST)
- d) D (DELETE)
- e) A (PUT)

| Pontuação | Critério |
|---|---|
| 5/5 | Todas as respostas corretas. Demonstra domínio dos métodos e suas semânticas. |
| 4/5 | Uma resposta incorreta. Compreensão sólida com pequena lacuna. |
| 3/5 | Duas respostas incorretas. Compreensão básica; confunde alguns verbos (ex.: PUT vs PATCH, POST para tudo). |
| 2/5 ou menos | Três ou mais incorretas. Revisão do conteúdo necessária. |

**Erros mais esperados:**
- Confundir PUT e PATCH — ambos atualizam, mas o escopo é diferente.
- Usar POST para operações que deveriam ser GET (pensamento procedural).

---

## Rubrica 2 — Exercício 2: Interpretação de Códigos de Status (M01-LO02)

**Tipo:** Associação (9 pares)  
**Pontuação máxima:** 9 pontos (1 ponto por par correto)

| Pontuação | Critério |
|---|---|
| 9/9 | Perfeito. Domínio completo dos códigos de status mais comuns. |
| 7–8/9 | Muito bom. Confunde um ou dois códigos adjacentes (ex.: 401 vs 403). |
| 5–6/9 | Satisfatório. Domina a família 2xx mas confunde 4xx e 5xx entre si. |
| Abaixo de 5 | Insuficiente. Recomenda-se revisar a tabela de códigos do M01. |

**Confusões mais esperadas:**
- 401 (Unauthorized) vs 403 (Forbidden): ambos negam acesso, mas por razões diferentes.
- 400 (Bad Request) vs 422 (Unprocessable Entity): diferença sutil (sintaxe vs. semântica).

---

## Rubrica 3 — Exercício 3: Design de URLs RESTful (M01-LO01, M01-LO03)

**Tipo:** Análise e correção (5 itens)  
**Pontuação máxima:** 10 pontos (2 pontos por item: 1 para identificar o problema, 1 para a correção)

| Critério | Descrição | Pontos |
|---|---|---|
| Identificação do problema | O aluno identifica corretamente que verbos na URL violam REST | 1 por item |
| Correção adequada | A URL corrigida usa substantivo plural, método correto e sem verbo | 1 por item |

**Critérios de qualidade para a correção:**
- URLs devem usar substantivos no plural (`/produtos`, `/usuarios`).
- Método HTTP correto para a intenção da operação.
- Parâmetros de identificação de recurso devem estar no path, não em query params.

---

## Rubrica 4 — Exercício 4: Análise de Cenário REST (M01-LO03)

**Tipo:** Dissertativo (2 perguntas)  
**Pontuação máxima:** 10 pontos (5 pontos por pergunta)

### Pergunta a — Compatibilidade com statelessness

| Nível | Critério | Pontos |
|---|---|---|
| Excelente | Identifica a violação, menciona a solução (token no header/id na URL), e explica por que statelessness importa. | 5 |
| Satisfatório | Identifica a violação e propõe solução, mas sem explicar as implicações. | 3–4 |
| Insuficiente | Não identifica claramente a violação ou a solução é incorreta. | 0–2 |

### Pergunta b — Vantagens do statelessness

| Nível | Critério | Pontos |
|---|---|---|
| Excelente | Menciona escalabilidade horizontal, ausência de sticky sessions, e pelo menos uma outra vantagem (resiliência, simplicidade). | 5 |
| Satisfatório | Menciona escalabilidade mas sem detalhar o mecanismo (sticky sessions). | 3–4 |
| Insuficiente | Resposta vaga ou incorreta. | 0–2 |

---

## Rubrica 5 — Exercício 5: Caso Prático (M01-LO01, M01-LO02, M01-LO03)

**Tipo:** Projeto curto / tabela de endpoints  
**Pontuação máxima:** 20 pontos

| Critério | Descrição | Pontos máximos |
|---|---|---|
| Cobertura | Criou pelo menos 10 endpoints cobrindo todas as operações solicitadas | 5 |
| Métodos corretos | Uso correto de GET, POST, PUT/PATCH, DELETE sem verbos nas URLs | 5 |
| URLs corretas | Substantivos no plural, hierarquia de recursos (posts/{id}/comentarios) | 5 |
| Códigos de status | Associação correta de 201/200/204 aos endpoints | 5 |

**Critério de hierarquia de recursos (sub-critério da coluna "URLs corretas"):**
- **Avançado:** Usa hierarquia RESTful corretamente para sub-recursos (ex.: `GET /posts/{id}/comentarios`, `POST /posts/{id}/comentarios/{cid}`).
- **Intermediário:** Usa recursos separados com referência por ID (ex.: `GET /comentarios?post_id=5`). Funcional, mas menos RESTful.
- **Insuficiente:** Mistura verbos na URL ou usa caminhos não hierárquicos (ex.: `POST /criarComentario`).

**Bônus (até 5 pontos extras):** Aluno inclui endpoints adicionais não solicitados com design correto (ex.: busca, filtros), demonstrando pensamento além do mínimo.

---

## Pontuação Total do Módulo M01

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 5 |
| Exercício 2 | 9 |
| Exercício 3 | 10 |
| Exercício 4 | 10 |
| Exercício 5 | 20 |
| **Total** | **54** |

**Escala de conceitos:**
- 48–54 pontos (89–100%): Excelente
- 38–47 pontos (70–88%): Satisfatório
- 27–37 pontos (50–69%): Precisa melhorar
- Abaixo de 27 (< 50%): Insuficiente — revisão do módulo recomendada
