# M05 — Rubricas de Avaliação: Persistência de Dados com SQLModel e PostgreSQL

**Módulo:** M05 — Persistência de Dados com SQLModel e PostgreSQL  
**Objetivos avaliados:** M05-LO01, M05-LO02, M05-LO03, M05-LO04

---

## Rubrica 1 — Exercício 1: Definindo o Modelo SQLModel (M05-LO01)

**Tipo:** Código + perguntas conceituais  
**Pontuação máxima:** 18 pontos

| Critério | Pontos |
|---|---|
| Modelo `Categoria` com `table=True`, campos corretos e `unique=True` no nome | 4 |
| Modelo `Produto` com `foreign_key="categoria.id"` corretamente declarado | 4 |
| Pergunta a — explica `unique=True` e o que ocorre com nome duplicado | 4 |
| Pergunta b — explica foreign key e a rejeição de produto com categoria inválida | 3 |
| Pergunta c — explica por que `id` é `Optional[int]` com `default=None` | 3 |

---

## Rubrica 2 — Exercício 2: Configurando Conexão e Criando Tabelas (M05-LO02, M05-LO04)

**Tipo:** Prático com verificação e perguntas  
**Pontuação máxima:** 18 pontos

| Critério | Pontos |
|---|---|
| `database.py` criado com engine, `get_session` e `create_db_and_tables` | 4 |
| `main.py` com `lifespan` funcionando e tabelas criadas sem erros | 4 |
| Pergunta a — lista as tabelas corretas via `\dt` | 3 |
| Pergunta b — explica que `create_all` usa `IF NOT EXISTS` e preserva dados | 4 |
| Pergunta c — menciona Alembic como solução para migrations em produção | 3 |

**Critério para pergunta c:** Citar "Alembic" com uma breve explicação (migrações versionadas) = 3 pontos. Citar Alembic sem contexto = 2 pontos. Não citar Alembic mas mencionar "limitação do create_all para mudanças de schema" = 1 ponto.

---

## Rubrica 3 — Exercício 3: Operações CRUD (M05-LO03)

**Tipo:** Prático com testes via Swagger + perguntas  
**Pontuação máxima:** 20 pontos

| Critério | Pontos |
|---|---|
| Endpoints CRUD criados e funcionando (POST, GET lista, GET by id, DELETE) | 8 |
| Cria duas categorias com sucesso | 2 |
| Lista as categorias e confirma os dois registros | 2 |
| Testa nome duplicado e observa o erro 500 | 4 |
| Deleta uma categoria e confirma a remoção | 4 |

**Atenção para a tarefa c:** O retorno 500 para nome duplicado é um bug intencional que será resolvido no Exercício 5. O objetivo é que o aluno observe e questione o comportamento incorreto.

---

## Rubrica 4 — Exercício 4: Atualização Parcial com PATCH (M05-LO03)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 18 pontos

| Critério | Pontos |
|---|---|
| Schema `CategoriaUpdate` e endpoint PATCH implementados corretamente | 6 |
| Pergunta a — explica `exclude_unset=True` vs `model_dump()` padrão | 6 |
| Pergunta b — confirma que apenas a descrição foi atualizada | 3 |
| Pergunta c — descreve o efeito de sobrescrever `nome` com `None` | 3 |

**Critério para pergunta a (completo):**
- Explica que `exclude_unset=True` retorna apenas campos enviados: 3 pontos.
- Explica que sem isso, campos omitidos viriam `None` e sobrescreveriam dados: 3 pontos adicionais.

---

## Pontuação Total do Módulo M05

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 18 |
| Exercício 2 | 18 |
| Exercício 3 | 20 |
| Exercício 4 | 18 |
| **Total** | **74** |

**Escala de conceitos:**
- 66–74 pontos (89–100%): Excelente
- 52–65 pontos (70–88%): Satisfatório
- 37–51 pontos (50–69%): Precisa melhorar
- Abaixo de 37 (< 50%): Insuficiente

**Observação:** O Exercício 5 (tratamento de IntegrityError) é um desafio opcional que demonstra maturidade profissional — tratar exceções corretamente é diferencial de um desenvolvedor pleno.
