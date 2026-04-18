# M06 — Paginação de Resultados

**Duração estimada:** 50 minutos  
**Pré-requisitos:** M05 — Persistência de Dados com SQLModel e PostgreSQL  
**Objetivos de aprendizagem:** M06-LO01, M06-LO02, M06-LO03, M06-LO04

---

## 1. Por que Paginar?

Imagine que seu sistema de e-commerce tem 500.000 produtos no banco de dados. Se um cliente fizer `GET /produtos`, você realmente vai carregar todos os 500.000 registros em memória, serializar para JSON e enviar pela rede? Isso:

- Consome memória excessiva no servidor.
- Torna a resposta lenta para o cliente.
- Pode derrubar o serviço sob carga.

**Paginação** é a técnica de retornar apenas um subconjunto dos dados por vez, permitindo que o cliente navegue pelos resultados em "páginas". É fundamental em qualquer API que retorna coleções.

Neste módulo, veremos três abordagens:
1. **Offset/Limit manual**: simples, direto, mas com limitações.
2. **fastapi-pagination com Page**: automação do offset/limit com metadados.
3. **fastapi-pagination com Cursor-Based**: abordagem moderna para grandes volumes.

---

## 2. Abordagem 1 — Paginação Manual com OFFSET e LIMIT

### O conceito

- **LIMIT**: número máximo de registros a retornar.
- **OFFSET**: número de registros a pular antes de começar a retornar.

Exemplo: para a página 3 com 10 itens por página → `OFFSET = (3-1) * 10 = 20`, `LIMIT = 10`.

### Implementação com SQLModel

```python
from fastapi import FastAPI, Depends, Query
from sqlmodel import Session, select, func
from database import get_session
from models import Produto

app = FastAPI()


@app.get("/produtos")
def listar_produtos(
    session: Session = Depends(get_session),
    offset: int = Query(default=0, ge=0, description="Número de registros a pular"),
    limit: int = Query(default=10, ge=1, le=100, description="Número de registros a retornar"),
):
    total = session.exec(select(func.count(Produto.id))).one()
    produtos = session.exec(
        select(Produto).offset(offset).limit(limit)
    ).all()

    return {
        "total": total,        # total de registros (query eficiente com COUNT)
        "offset": offset,
        "limit": limit,
        "data": produtos,
    }
```

### Limitações da Paginação por Offset

1. **Performance em grandes tabelas**: `OFFSET 50000` faz o banco percorrer 50.000 registros antes de retornar os próximos — lento.
2. **Inconsistência por inserções**: se novos registros forem inseridos entre duas requisições, a "página 2" pode repetir ou pular itens.
3. **Custo de contar o total**: `SELECT COUNT(*)` para retornar o total é uma query adicional que pode ser cara.

---

## 3. Abordagem 2 — fastapi-pagination com Page

A biblioteca `fastapi-pagination` automatiza o padrão de paginação, evitando código repetitivo em cada endpoint.

### Instalação

```bash
uv add fastapi-pagination
```

### Configuração no main.py

```python
from fastapi import FastAPI
from fastapi_pagination import add_pagination

app = FastAPI()
add_pagination(app)  # registra os hooks necessários para paginação funcionar
```

### Usando o tipo Page

```python
from fastapi import Depends
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from database import get_session
from models import Produto


@app.get("/produtos", response_model=Page[Produto])
def listar_produtos(session: Session = Depends(get_session)):
    return paginate(session, select(Produto))
```

É só isso. O `paginate` do `fastapi-pagination` aceita a sessão e o statement `select`, e automaticamente:
- Lê os parâmetros `page` e `size` da query string.
- Executa a query com o OFFSET e LIMIT corretos.
- Retorna um objeto `Page` com os campos `items`, `total`, `page`, `size` e `pages`.

### Resposta do tipo Page

```json
{
  "items": [...],
  "total": 158,
  "page": 1,
  "size": 10,
  "pages": 16
}
```

### Customizando os parâmetros padrão

```python
from fastapi_pagination import Page
from fastapi_pagination.customization import CustomizedPage, UseParamsFields
from pydantic import Field

# Página com tamanho padrão 20 e máximo de 50
CustomPage = CustomizedPage[
    Page,
    UseParamsFields(size=Query(default=20, ge=1, le=50)),
]
```

---

## 4. Abordagem 3 — Paginação por Cursor (Cursor-Based)

### O problema do offset em escala

Imagine uma timeline com milhões de posts (como Twitter/Instagram). Paginação por offset seria inviável. O **cursor-based pagination** resolve isso: em vez de pular N registros, você usa um "cursor" — geralmente o ID ou timestamp do último item retornado — para buscar os próximos.

### Vantagens

- **Performance constante**: a query usa `WHERE id > cursor` com índice — é O(1) em vez de O(N).
- **Sem duplicatas/saltos**: inserções não afetam a consistência da paginação.
- **Ideal para feeds e listas ordenadas em tempo real**.

### Desvantagem

- **Não permite navegação direta por página**: você não pode ir para a "página 5" sem percorrer as anteriores.
- O cursor deve ser estável (geralmente `id` ou `created_at` com índice).

### Implementação com fastapi-pagination (CursorPage)

```python
from fastapi_pagination.cursor import CursorPage
from fastapi_pagination.ext.sqlmodel import paginate
from sqlmodel import Session, select
from database import get_session
from models import Produto


@app.get("/produtos/cursor", response_model=CursorPage[Produto])
def listar_produtos_cursor(session: Session = Depends(get_session)):
    # IMPORTANTE: o statement deve ter uma ordenação definida
    return paginate(session, select(Produto).order_by(Produto.id.asc()))
```

### Resposta do tipo CursorPage

```json
{
  "items": [...],
  "next_page": "eyJpZCI6IDEwfQ==",   ← cursor codificado em base64
  "previous_page": null
}
```

O cliente usa `?cursor=eyJpZCI6IDEwfQ==` para buscar a próxima página.

### Implementação manual (sem biblioteca)

Para entender o mecanismo por baixo, veja como seria implementado manualmente:

```python
@app.get("/produtos/scroll")
def listar_produtos_scroll(
    session: Session = Depends(get_session),
    cursor: int | None = Query(default=None, description="ID do último item visto"),
    limit: int = Query(default=10, ge=1, le=100),
):
    query = select(Produto).order_by(Produto.id).limit(limit)

    if cursor is not None:
        # Retorna apenas itens com id MAIOR que o cursor
        query = query.where(Produto.id > cursor)

    produtos = session.exec(query).all()

    next_cursor = produtos[-1].id if len(produtos) == limit else None

    return {
        "data": produtos,
        "next_cursor": next_cursor,
    }
```

---

## 5. Comparação das Abordagens

| Critério | Offset/Limit Manual | Page (fastapi-pagination) | Cursor-Based |
|---|---|---|---|
| Facilidade de implementação | Alta | Muito alta | Média |
| Performance em tabelas grandes | Baixa | Baixa | Alta |
| Permite "ir para página N" | Sim | Sim | Não |
| Consistência com dados mutáveis | Baixa | Baixa | Alta |
| Ideal para | Protótipos, dados pequenos | A maioria dos casos | Feeds, listas em tempo real |
| Suporte no fastapi-pagination | Manual | Nativo | Nativo (CursorPage) |

### Quando escolher cada abordagem?

- **Offset/Limit manual**: quando você precisa de controle total ou está aprendendo.
- **Page**: para a grande maioria das APIs com coleções estáticas ou de crescimento lento.
- **Cursor-Based**: quando a tabela tem milhões de registros, há inserções frequentes, ou você está construindo uma timeline/feed.

---

## 6. Adicionando Filtros com Paginação

A paginação deve funcionar junto com filtros:

```python
from typing import Optional
from fastapi import Query

@app.get("/produtos", response_model=Page[Produto])
def listar_produtos(
    session: Session = Depends(get_session),
    nome: Optional[str] = Query(default=None),
    ativo: Optional[bool] = Query(default=None),
):
    query = select(Produto)
    if nome:
        query = query.where(Produto.nome.contains(nome))
    if ativo is not None:
        query = query.where(Produto.ativo == ativo)

    return paginate(session, query)
```

---

## Resumo do Módulo

- Paginação é essencial para qualquer endpoint que retorna coleções — nunca retorne todos os registros sem limite.
- Paginação por offset/limit é simples, mas tem performance O(N) e inconsistências em dados mutáveis.
- `fastapi-pagination` com `Page` automatiza o padrão offset/limit com metadados completos (total, pages).
- Cursor-based pagination tem performance O(1) e consistência em dados mutáveis, mas não permite navegação direta por página.
- Sempre combine paginação com `ORDER BY` para resultados determinísticos.
- Para a maioria dos casos de uso acadêmicos e profissionais, `Page` do fastapi-pagination é a escolha certa.
