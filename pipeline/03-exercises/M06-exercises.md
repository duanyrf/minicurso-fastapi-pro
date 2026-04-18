# M06 — Exercícios: Paginação de Resultados

**Módulo:** M06 — Paginação de Resultados  
**Objetivos cobertos:** M06-LO01, M06-LO02, M06-LO03, M06-LO04

---

## Exercício 1 — Paginação Manual com OFFSET e LIMIT (M06-LO01)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Com o projeto do M05 em mãos (com tabela `Produto` e banco PostgreSQL rodando), implemente a paginação manual no endpoint `GET /produtos`:

```python
from fastapi import FastAPI, Depends, Query
from sqlmodel import Session, select
from database import get_session
from models import Produto


@app.get("/produtos")
def listar_produtos(
    session: Session = Depends(get_session),
    offset: int = Query(default=0, ge=0, description="Registros a pular"),
    limit: int = Query(default=10, ge=1, le=100, description="Registros a retornar"),
):
    total_query = select(Produto)
    total = session.exec(select(func.count(Produto.id))).one()

    produtos = session.exec(
        select(Produto).offset(offset).limit(limit)
    ).all()

    return {
        "total": total,
        "offset": offset,
        "limit": limit,
        "pagina_atual": (offset // limit) + 1,
        "total_paginas": -(-total // limit),  # divisão com teto (ceiling division)
        "data": produtos,
    }
```

**Tarefas:**

a) Insira pelo menos 25 produtos no banco (pode usar um loop no startup ou inserir manualmente pelo Swagger).

b) Acesse `GET /produtos?offset=0&limit=10` — quantos produtos aparecem?

c) Acesse `GET /produtos?offset=10&limit=10` — quais produtos aparecem?

d) Acesse `GET /produtos?offset=0&limit=101` — o que acontece? Por quê?

e) Calcule manualmente: com 25 produtos e `limit=10`, qual é a `pagina_atual` e `total_paginas` para `offset=20`?

**Respostas:**

b) 10 produtos (os primeiros 10).

c) Os produtos de id 11 a 20 (os próximos 10).

d) Retorna `422 Unprocessable Entity` — o `Query(le=100)` impede valores acima de 100.

e) `pagina_atual = (20 // 10) + 1 = 3`, `total_paginas = ceil(25 / 10) = 3`.

---

## Exercício 2 — Paginação com fastapi-pagination (Page) (M06-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica a Intermediária

Instale e configure o `fastapi-pagination`:

```bash
uv add fastapi-pagination
```

Adapte o `main.py`:

```python
from fastapi import FastAPI, Depends
from fastapi_pagination import Page, add_pagination
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from database import get_session
from models import Produto

app = FastAPI()
add_pagination(app)


@app.get("/produtos/pagina", response_model=Page[Produto])
def listar_produtos_page(session: Session = Depends(get_session)):
    return paginate(session, select(Produto))
```

**Tarefas:**

a) Acesse `GET /produtos/pagina?page=1&size=5`. Quantos campos aparecem na resposta? Quais são eles?

b) Acesse `GET /produtos/pagina?page=3&size=5`. O que muda em relação à página 1?

c) Compare a quantidade de código deste exercício com a do Exercício 1. Qual a diferença?

d) O campo `pages` na resposta indica o número total de páginas. Com 25 produtos e `size=5`, qual o valor esperado para `pages`?

**Respostas:**

a) Os campos são: `items` (lista de produtos), `total` (total de registros), `page` (página atual), `size` (tamanho da página), `pages` (total de páginas).

c) Muito menos código — sem lógica manual de offset/limit, sem cálculo de página atual, sem query de count separada.

d) `pages = ceil(25 / 5) = 5`.

---

## Exercício 3 — Paginação com Cursor-Based (M06-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Adicione o endpoint de paginação por cursor:

```python
from fastapi_pagination.cursor import CursorPage
from sqlmodel import select


@app.get("/produtos/cursor", response_model=CursorPage[Produto])
def listar_produtos_cursor(session: Session = Depends(get_session)):
    # Ordenação obrigatória para cursor-based pagination
    return paginate(session, select(Produto).order_by(Produto.id.asc()))
```

**Tarefas:**

a) Acesse `GET /produtos/cursor` (sem parâmetros). Quais campos aparecem na resposta? O que é `next_page`?

b) Copie o valor de `next_page` da primeira resposta e faça `GET /produtos/cursor?cursor=<valor_copiado>`. O que acontece?

c) Continue navegando até que `next_page` seja `null`. O que isso significa?

d) Tente acessar uma "página anterior" na paginação por cursor. É possível voltar para a "página 2" diretamente? Por quê?

**Respostas:**

a) Os campos são: `items`, `next_page` (cursor para a próxima página), `previous_page` (cursor para a página anterior).

b) A API retorna os próximos N itens a partir do cursor informado.

c) `next_page = null` indica que não há mais itens — você chegou ao fim da lista.

d) Não é possível ir diretamente para uma página específica — o cursor é sequencial. Você só pode avançar usando `next_page` ou retroceder usando `previous_page`.

---

## Exercício 4 — Paginação com Filtros (M06-LO02, M06-LO04)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Combine paginação `Page` com filtros de busca:

```python
from typing import Optional

@app.get("/produtos/busca", response_model=Page[Produto])
def buscar_produtos(
    session: Session = Depends(get_session),
    nome: Optional[str] = Query(default=None, description="Filtro por nome"),
    ativo: Optional[bool] = Query(default=None, description="Filtro por status"),
):
    query = select(Produto)
    if nome:
        query = query.where(Produto.nome.contains(nome))
    if ativo is not None:
        query = query.where(Produto.ativo == ativo)

    return paginate(session, query)
```

**Tarefas:**

a) Acesse `GET /produtos/busca?nome=teclado&size=5`. Quantos produtos aparecem?

b) Acesse `GET /produtos/busca?ativo=false`. O que o campo `total` indica?

c) Combine os filtros: `GET /produtos/busca?nome=teclado&ativo=true&size=3`.

---

## Exercício 5 — Análise Comparativa (M06-LO04)

**Tipo:** Dissertativo  
**Dificuldade:** Intermediária a Avançada

Responda às seguintes questões de análise:

**a)** Uma rede social com 50 milhões de usuários precisa de um endpoint que retorna o feed de posts de um usuário em tempo real. Posts são inseridos constantemente. Qual abordagem de paginação você escolheria? Justifique.

**Resposta esperada:** Cursor-Based. A paginação por offset seria impraticável em 50 milhões de registros (`OFFSET 5000000` escaneia 5 milhões de linhas). Além disso, com inserções constantes, a paginação por offset causaria posts duplicados ou pulados entre páginas. O cursor garante consistência e performance O(1) com índice no campo de ordenação (geralmente `created_at` ou `id`).

**b)** Um sistema de relatórios precisa gerar uma listagem paginada de transações financeiras do mês, onde o usuário pode navegar diretamente para qualquer página. Qual abordagem você escolheria?

**Resposta esperada:** `Page` com fastapi-pagination. O requisito de navegar para qualquer página específica exige offset/limit. Como é um relatório de período fixo (o mês), o conjunto de dados é estável (novas transações não afetam páginas já carregadas), então as inconsistências do offset são irrelevantes.

**c)** Quais são os dois problemas principais da paginação por offset que a paginação por cursor resolve?

**Resposta esperada:**
1. **Performance**: offset escaneia N linhas antes de retornar os resultados (O(N)); cursor usa `WHERE id > N` com índice (O(log N) ou O(1) com índice).
2. **Consistência**: inserções entre requisições podem fazer itens aparecerem duplicados ou serem pulados na paginação por offset. O cursor é imune a isso pois a posição é absoluta (baseada no valor do cursor, não em um número de posição relativa).
