# M02 — Rubricas de Avaliação: Ambiente de Desenvolvimento com UV e FastAPI

**Módulo:** M02 — Ambiente de Desenvolvimento com UV e FastAPI  
**Objetivos avaliados:** M02-LO01, M02-LO02, M02-LO03

---

## Rubrica 1 — Exercício 1: Criação do Projeto com UV (M02-LO01)

**Tipo:** Prático (hands-on) com entrega do pyproject.toml  
**Pontuação máxima:** 10 pontos

| Critério | Pontos |
|---|---|
| UV instalado e verificado com `uv --version` | 2 |
| Projeto criado com `uv init exercicio-fastapi` | 2 |
| `fastapi` presente nas dependências do `pyproject.toml` | 2 |
| `uvicorn` presente nas dependências do `pyproject.toml` | 2 |
| `requires-python = ">=3.12"` presente | 2 |

---

## Rubrica 2 — Exercício 2: Primeira Aplicação FastAPI (M02-LO02)

**Tipo:** Prático com perguntas de reflexão  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Aplicação criada e servidor rodando sem erros | 3 |
| Pergunta a (--reload comportamento) — resposta correta | 4 |
| Pergunta b (--reload explicação e uso em produção) — resposta correta | 4 |
| Pergunta c (404 para rota inexistente) — resposta correta com código de status | 4 |

**Critério para pergunta b (completo):**
- Menciona que `--reload` monitora mudanças nos arquivos: 2 pontos.
- Menciona overhead/instabilidade em produção: 2 pontos adicionais.

---

## Rubrica 3 — Exercício 3: Explorando a Documentação Automática (M02-LO03)

**Tipo:** Exploração guiada com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Acessa `/docs` e identifica os endpoints corretamente | 3 |
| Executa "Try it out" e descreve o response body correto | 4 |
| Descreve diferença visual entre Swagger UI e ReDoc | 4 |
| Explica o que é o `openapi.json` e seu propósito | 4 |

**Critério para explicação do openapi.json (completo):**
- É o schema OpenAPI da API: 2 pontos.
- Pode ser importado em ferramentas externas: 2 pontos adicionais.

---

## Rubrica 4 — Exercício 4: Endpoints com Parâmetros de Path (M02-LO02)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Endpoints adicionados e funcionando | 3 |
| Pergunta a — resposta JSON correta do usuário 1 | 3 |
| Pergunta b — identifica que 200 para recurso inexistente está semanticamente errado | 5 |
| Pergunta c — explica que 422 é retornado por falha de validação de tipo | 4 |

**Destaque para pergunta b:** Alunos que identificam a inconsistência (200 para recurso não encontrado) e propõem a correção (404) demonstram pensamento crítico além do mínimo esperado — merecem nota máxima e reconhecimento verbal.

---

## Pontuação Total do Módulo M02

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 10 |
| Exercício 2 | 15 |
| Exercício 3 | 15 |
| Exercício 4 | 15 |
| **Total** | **55** |

**Escala de conceitos:**
- 49–55 pontos (89–100%): Excelente
- 38–48 pontos (70–88%): Satisfatório
- 27–37 pontos (50–69%): Precisa melhorar
- Abaixo de 27 (< 50%): Insuficiente

**Observação:** O Exercício 5 (desafio) é opcional e não entra no total — mas alunos que o completam corretamente demonstram autonomia e iniciativa. Valorize verbalmente.
