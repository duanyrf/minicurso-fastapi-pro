# M05 — Persistência de Dados com SQLModel e PostgreSQL

**Duração estimada:** 30 minutos  
**Pré-requisitos:** M03 — Validação de Dados com Pydantic; M04 — Infraestrutura com Docker Compose  
**Objetivos de aprendizagem:** M05-LO01, M05-LO02, M05-LO03, M05-LO04

---

## 1. Por que SQLModel?

O SQLModel é uma biblioteca criada por Sebastián Ramírez — o mesmo criador do FastAPI. Ele resolve um problema clássico: em um projeto FastAPI típico, você precisa de:

1. **Modelos SQLAlchemy** para mapear tabelas do banco de dados.
2. **Modelos Pydantic** para validar dados de entrada e serializar saídas.

Sem SQLModel, você acaba com duas classes quase idênticas para cada entidade, o que é tedioso e propenso a inconsistências. O SQLModel combina os dois em uma única classe que funciona como **tabela do banco** e **schema Pydantic** ao mesmo tempo.

### Instalação

```bash
uv add sqlmodel psycopg2-binary
```

- `sqlmodel`: o ORM em si (já inclui SQLAlchemy e Pydantic como dependências).
- `psycopg2-binary`: driver PostgreSQL para Python.

---

## 2. Definindo Modelos SQLModel

Um modelo SQLModel que representa uma tabela é definido com `table=True`:

```python
from sqlmodel import SQLModel, Field
from typing import Optional


class Produto(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(index=True)
    preco: float = Field(gt=0)
    estoque: int = Field(default=0, ge=0)
    ativo: bool = Field(default=True)
```

- `table=True`: indica que esta classe representa uma tabela no banco.
- `id: Optional[int] = Field(default=None, primary_key=True)`: o `id` é a chave primária, gerada automaticamente pelo banco (auto-increment). É `Optional` porque não existe antes de ser inserido.
- `Field(index=True)`: cria um índice no banco para acelerar buscas por esse campo.
- Os demais campos usam as mesmas restrições do Pydantic (`gt`, `ge`, etc.).

### Separando schemas de criação e resposta

Uma boa prática é ter schemas separados para cada operação:

```python
from sqlmodel import SQLModel, Field
from typing import Optional


# Schema para criação (sem id)
class ProdutoCreate(SQLModel):
    nome: str = Field(min_length=2, max_length=100)
    preco: float = Field(gt=0)
    estoque: int = Field(default=0, ge=0)
    ativo: bool = True


# Schema para atualização parcial (todos os campos opcionais)
class ProdutoUpdate(SQLModel):
    nome: Optional[str] = Field(default=None, min_length=2, max_length=100)
    preco: Optional[float] = Field(default=None, gt=0)
    estoque: Optional[int] = Field(default=None, ge=0)
    ativo: Optional[bool] = None


# Modelo de banco de dados (com id)
class Produto(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(index=True)
    preco: float
    estoque: int = Field(default=0)
    ativo: bool = Field(default=True)


# Schema de resposta (pode ser o próprio Produto, ou um alias)
class ProdutoResponse(SQLModel):
    id: int
    nome: str
    preco: float
    estoque: int
    ativo: bool
```

---

## 3. Configurando a Conexão com PostgreSQL

Crie um arquivo `database.py` na raiz do projeto:

```python
from sqlmodel import SQLModel, create_engine, Session
from typing import Generator

# String de conexão — em produção, use variável de ambiente
DATABASE_URL = "postgresql://api_user:api_password@localhost:5432/api_db"

# O engine é criado uma vez e reutilizado
engine = create_engine(DATABASE_URL, echo=True)
# echo=True imprime as queries SQL no terminal — útil para debug,
# desative em produção


def create_db_and_tables():
    """Cria todas as tabelas definidas nos modelos SQLModel."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """
    Gera uma sessão de banco de dados.
    Usada como dependência injetada nos endpoints do FastAPI.
    """
    with Session(engine) as session:
        yield session
```

### Criando as tabelas na inicialização

No `main.py`, chame `create_db_and_tables()` no evento de startup do FastAPI:

```python
from fastapi import FastAPI
from database import create_db_and_tables

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()
```

> **Nota:** `@app.on_event("startup")` está deprecado em favor do `lifespan` context manager nas versões mais recentes do FastAPI. Veja a versão moderna a seguir.

### Versão moderna com lifespan

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Executado na inicialização
    create_db_and_tables()
    yield
    # Executado no encerramento (cleanup)


app = FastAPI(lifespan=lifespan)
```

---

## 4. Injetando a Sessão como Dependência

A função `get_session` usa `yield` para que o FastAPI possa gerenciar o ciclo de vida da sessão: ela é aberta antes do endpoint ser executado e fechada (com commit ou rollback automático) após a resposta ser enviada.

```python
from fastapi import FastAPI, Depends
from sqlmodel import Session
from database import get_session

app = FastAPI()

@app.get("/exemplo")
def exemplo(session: Session = Depends(get_session)):
    # 'session' está disponível aqui e é fechada automaticamente ao final
    ...
```

---

## 5. Operações CRUD

### Create — Criar um novo registro

```python
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select
from database import get_session
from models import Produto, ProdutoCreate, ProdutoResponse

app = FastAPI()


@app.post("/produtos", response_model=ProdutoResponse, status_code=201)
def criar_produto(
    produto_data: ProdutoCreate,
    session: Session = Depends(get_session),
):
    produto = Produto.model_validate(produto_data)
    session.add(produto)
    session.commit()
    session.refresh(produto)  # atualiza o objeto com o id gerado pelo banco
    return produto
```

### Read — Listar todos os registros

```python
@app.get("/produtos", response_model=list[ProdutoResponse])
def listar_produtos(session: Session = Depends(get_session)):
    produtos = session.exec(select(Produto)).all()
    return produtos
```

### Read — Buscar por ID

```python
@app.get("/produtos/{produto_id}", response_model=ProdutoResponse)
def get_produto(produto_id: int, session: Session = Depends(get_session)):
    produto = session.get(Produto, produto_id)
    if produto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com id {produto_id} não encontrado.",
        )
    return produto
```

### Update — Atualização parcial (PATCH)

```python
@app.patch("/produtos/{produto_id}", response_model=ProdutoResponse)
def atualizar_produto(
    produto_id: int,
    produto_update: ProdutoUpdate,
    session: Session = Depends(get_session),
):
    produto = session.get(Produto, produto_id)
    if produto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com id {produto_id} não encontrado.",
        )

    # Atualiza apenas os campos enviados (exclui None)
    dados_para_atualizar = produto_update.model_dump(exclude_unset=True)
    for campo, valor in dados_para_atualizar.items():
        setattr(produto, campo, valor)

    session.add(produto)
    session.commit()
    session.refresh(produto)
    return produto
```

> **`exclude_unset=True`**: garante que apenas os campos realmente enviados pelo cliente sejam atualizados. Sem isso, campos não enviados sobrescreveriam os valores existentes com `None`.

### Delete — Remover um registro

```python
from fastapi import Response

@app.delete("/produtos/{produto_id}", status_code=204)
def deletar_produto(
    produto_id: int,
    session: Session = Depends(get_session),
):
    produto = session.get(Produto, produto_id)
    if produto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com id {produto_id} não encontrado.",
        )
    session.delete(produto)
    session.commit()
    return None
```

---

## 6. Filtrando Registros com where

O `select` do SQLModel suporta cláusulas `where` para filtrar resultados:

```python
@app.get("/produtos", response_model=list[ProdutoResponse])
def buscar_produtos(
    nome: str | None = None,
    ativo: bool | None = None,
    session: Session = Depends(get_session),
):
    query = select(Produto)

    if nome:
        query = query.where(Produto.nome.contains(nome))
    if ativo is not None:
        query = query.where(Produto.ativo == ativo)

    produtos = session.exec(query).all()
    return produtos
```

---

## 7. Estrutura Final do Projeto

Ao final deste módulo, o projeto deve ter a seguinte estrutura:

```
minha-api/
├── docker-compose.yml
├── pyproject.toml
├── .env                    ← credenciais (não commitado)
├── main.py                 ← app FastAPI e endpoints
├── database.py             ← engine, get_session, create_db_and_tables
└── models.py               ← modelos SQLModel e schemas Pydantic
```

---

## Resumo do Módulo

- SQLModel unifica modelos ORM e schemas Pydantic em uma única classe.
- `table=True` indica que a classe representa uma tabela no banco de dados.
- Separe schemas de criação (`ProdutoCreate`), atualização (`ProdutoUpdate`) e resposta (`ProdutoResponse`).
- O `engine` é criado uma vez; `Session` é injetada nos endpoints via `Depends(get_session)`.
- `SQLModel.metadata.create_all(engine)` cria automaticamente as tabelas no banco.
- As operações CRUD seguem o padrão: `session.add()` + `session.commit()` + `session.refresh()` para escrita; `session.get()` e `session.exec(select(...))` para leitura.
- `model_dump(exclude_unset=True)` é essencial para atualizações parciais com PATCH.

---

## Próximos Passos: Migrations com Alembic

O `create_all` funciona bem para desenvolvimento, mas não gerencia mudanças de schema em produção — ele não remove colunas, não renomeia tabelas e não reverte alterações. Para projetos reais, use o **Alembic**, a ferramenta oficial de migrations do SQLAlchemy (e, por extensão, do SQLModel).

- **Documentação oficial:** https://alembic.sqlalchemy.org/
- **Integração com SQLModel:** O Alembic funciona com SQLModel porque SQLModel é baseado em SQLAlchemy. Basta configurar o `env.py` para importar seus modelos SQLModel.
- **Fluxo típico:** `alembic revision --autogenerate -m "add produto table"` → `alembic upgrade head`.
