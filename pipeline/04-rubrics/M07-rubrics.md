# M07 — Rubricas de Avaliação: Cache de Dados com Redis

**Módulo:** M07 — Cache de Dados com Redis  
**Objetivos avaliados:** M07-LO01, M07-LO02, M07-LO03, M07-LO04

---

## Rubrica 1 — Exercício 1: Configurando a Conexão com Redis (M07-LO01)

**Tipo:** Prático com perguntas conceituais  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| `cache.py` criado com `redis.from_url` e função `get_redis` | 4 |
| Script de teste executa com sucesso e exibe `Redis respondeu: pong` | 3 |
| Pergunta a — identifica `ConnectionError` e descreve a mensagem | 3 |
| Pergunta b — descreve diferença com/sem `decode_responses=True` (bytes vs str) | 2 |
| Pergunta c — explica pool de conexões e vantagem sobre múltiplas instâncias | 3 |

---

## Rubrica 2 — Exercício 2: Implementando Cache-Aside (M07-LO02)

**Tipo:** Prático com verificação de comportamento  
**Pontuação máxima:** 20 pontos

| Critério | Pontos |
|---|---|
| Endpoint `GET /produtos/{id}` com Cache-Aside implementado corretamente | 6 |
| Pergunta a — observa `[CACHE MISS]` na primeira chamada | 3 |
| Pergunta b — observa `[CACHE HIT]` na segunda chamada | 3 |
| Pergunta c — verifica chave no Redis via `redis-cli` e relata o TTL | 4 |
| Pergunta d — descreve diferença perceptível de tempo entre MISS e HIT | 4 |

**Critério para pergunta d (completo):** Aluno que usa ferramentas de medição (Swagger, curl, Postman) e cita valores numéricos de tempo demonstra rigor técnico.

---

## Rubrica 3 — Exercício 3: Invalidação de Cache (M07-LO03)

**Tipo:** Prático com verificação via redis-cli  
**Pontuação máxima:** 20 pontos

| Critério | Pontos |
|---|---|
| Endpoint PATCH com `redis_client.delete(cache_key)` implementado | 5 |
| Pergunta a+b — verifica que chave existe antes do PATCH (`exists = 1`) | 4 |
| Pergunta c+d — verifica que chave foi deletada após PATCH (`exists = 0`) | 4 |
| Pergunta e — observa CACHE MISS e preço atualizado após invalidação | 4 |
| Explicação do que aconteceria sem invalidação — resposta completa | 3 |

**Critério para a resposta da pergunta final:** Aluno deve mencionar "cache stale" ou "dado desatualizado" e o intervalo de tempo até o TTL expirar. Respostas que apenas dizem "veria dado errado" sem mencionar o TTL recebem 1 ponto.

---

## Rubrica 4 — Exercício 4: Invalidação em Massa com scan_iter (M07-LO03)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Cache de lista implementado com chave parametrizada | 5 |
| Função `invalidar_caches_lista` implementada com `scan_iter` | 3 |
| Pergunta a — explica bloqueio do `KEYS` vs não-bloqueio do `SCAN` | 4 |
| Pergunta b — explica que `delete()` sem argumentos não lança erro | 1 |
| Pergunta c — descreve a possível lentidão e menciona estratégias alternativas | 2 |

---

## Rubrica 5 — Exercício 5: Análise de TTL e Trade-offs (M07-LO04)

**Tipo:** Dissertativo  
**Pontuação máxima:** 20 pontos (5 pontos por cenário)

| Cenário | Critério de pontuação máxima |
|---|---|
| a (produto e-commerce) | Propõe TTL de 5–30 min E justifica com baixa volatilidade do produto E menciona invalidação como complemento |
| b (notícias) | Propõe TTL de 30–60s E justifica com alta frequência de atualizações |
| c (configurações) | Propõe TTL de 1–6h E justifica com extrema estabilidade E menciona invalidação explícita em mudanças |
| d (busca textual) | Propõe TTL de 1–2 min E justifica benefício em buscas populares E menciona que resultados podem mudar |

**Critério de excelência geral:** Alunos que mencionam a combinação "TTL + invalidação explícita" como estratégia ótima (melhor dos dois mundos) demonstram raciocínio de engenheiro pleno.

---

## Pontuação Total do Módulo M07

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 15 |
| Exercício 2 | 20 |
| Exercício 3 | 20 |
| Exercício 4 | 15 |
| Exercício 5 | 20 |
| **Total** | **90** |

**Escala de conceitos:**
- 81–90 pontos (89–100%): Excelente
- 63–80 pontos (70–88%): Satisfatório
- 45–62 pontos (50–69%): Precisa melhorar
- Abaixo de 45 (< 50%): Insuficiente
