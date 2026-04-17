# M05 — Exercícios: Persistência de Dados com SQLModel e PostgreSQL

**Módulo:** M05 — Persistência de Dados com SQLModel e PostgreSQL  
**Objetivos cobertos:** M05-LO01, M05-LO02, M05-LO03, M05-LO04

---

## Exercício 1 — Definindo o Modelo SQLModel (M05-LO01)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Crie um arquivo `models.py` com os modelos para uma entidade `Categoria` e uma entidade `Produto`:

```python
from sqlmodel import SQLModel, Field
from typing import Optional


class CategoriaCreate(SQLModel):
    nome: str = Field(min_length=2, max_length=60)
    descricao: Optional[str] = Field(default=None, max_length=300)


class Categoria(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(index=True, unique=True)
    descricao: Optional[str] = None


class ProdutoCreate(SQLModel):
    nome: str = Field(min_length=2, max_length=100)
    preco: float = Field(gt=0)
    estoque: int = Field(default=0, ge=0)
    categoria_id: int


class Produto(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(index=True)
    preco: float
    estoque: int = Field(default=0)
    ativo: bool = Field(default=True)
    categoria_id: int = Field(foreign_key="categoria.id")
```

**Perguntas:**

a) O que faz o parâmetro `unique=True` no campo `nome` da categoria? O que acontece no banco se você tentar inserir duas categorias com o mesmo nome?

b) O que é uma `foreign_key`? O que acontece no banco se você tentar criar um produto com `categoria_id` referenciando uma categoria que não existe?

c) Por que o campo `id` é `Optional[int]` e tem `default=None`? O que seria diferente se você declarasse `id: int` sem `Optional`?

**Respostas:**

a) `unique=True` cria uma restrição de unicidade no banco. Tentar inserir uma categoria com nome duplicado lança uma exceção de integridade (`IntegrityError`).

b) Uma `foreign_key` cria uma restrição referencial que garante a integridade dos dados — um produto não pode existir sem uma categoria válida. O banco rejeitará a inserção com uma `ForeignKeyViolation`.

c) O `id` é `Optional` porque ainda não existe antes de ser inserido no banco (quem gera é o banco, com auto-increment). Se fosse `id: int` sem `Optional`, o Pydantic exigiria um valor na construção do objeto.

---

## Exercício 2 — Configurando a Conexão e Criando as Tabelas (M05-LO02, M05-LO04)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Certifique-se de que o Docker Compose está rodando (`docker compose up -d`).

Crie o arquivo `database.py`:

```python
from sqlmodel import SQLModel, create_engine, Session
from typing import Generator

DATABASE_URL = "postgresql://api_user:api_password@localhost:5432/api_db"

engine = create_engine(DATABASE_URL, echo=True)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
```

Crie o `main.py` com o lifespan:

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)
```

Execute:
```bash
uv run uvicorn main:app --reload
```

**Verificação:** No terminal, você deve ver as queries SQL de criação das tabelas (graças ao `echo=True`). Verifique também no banco:

```bash
docker compose exec postgres psql -U api_user -d api_db -c "\dt"
```

**Perguntas:**

a) O que o `\dt` mostra no psql? Quais tabelas aparecem?

b) O que acontece se você rodar `create_db_and_tables()` duas vezes (reiniciar o servidor)? As tabelas são recriadas ou os dados são preservados?

c) Qual a limitação do `create_all` para projetos em produção? O que é preferível usar em produção? (Dica: pesquise "Alembic migrations")

**Respostas:**

a) `\dt` lista as tabelas existentes no banco. Devem aparecer `categoria` e `produto`.

b) O `create_all` usa `IF NOT EXISTS` internamente — se as tabelas já existem, não faz nada. Os dados são preservados.

c) `create_all` não gerencia mudanças de schema (ex.: adicionar uma coluna a uma tabela existente). Em produção, usa-se o Alembic, que gera arquivos de migração versionados.

---

## Exercício 3 — Operações CRUD Completas (M05-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Implemente os endpoints CRUD para `Categoria` no `main.py`:

```python
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select
from database import get_session
from models import Categoria, CategoriaCreate

# (mantendo o app e lifespan de antes)

@app.post("/categorias", response_model=Categoria, status_code=201)
def criar_categoria(
    categoria_data: CategoriaCreate,
    session: Session = Depends(get_session),
):
    categoria = Categoria.model_validate(categoria_data)
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria


@app.get("/categorias", response_model=list[Categoria])
def listar_categorias(session: Session = Depends(get_session)):
    return session.exec(select(Categoria)).all()


@app.get("/categorias/{categoria_id}", response_model=Categoria)
def get_categoria(categoria_id: int, session: Session = Depends(get_session)):
    categoria = session.get(Categoria, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria nao encontrada.")
    return categoria


@app.delete("/categorias/{categoria_id}", status_code=204)
def deletar_categoria(categoria_id: int, session: Session = Depends(get_session)):
    categoria = session.get(Categoria, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria nao encontrada.")
    session.delete(categoria)
    session.commit()
    return None
```

**Tarefas:**

a) Usando o Swagger UI (`/docs`), crie duas categorias: "Eletrônicos" e "Móveis".

b) Liste todas as categorias e confirme que ambas aparecem.

c) Tente criar uma terceira categoria com o nome "Eletrônicos" novamente. O que acontece? Qual o código de status e a mensagem de erro?

d) Delete a categoria "Eletrônicos" e confirme com `GET /categorias`.

**Resposta para c):** O banco retorna uma `IntegrityError` por violação da restrição `unique`. O FastAPI não captura isso automaticamente — você verá um `500 Internal Server Error`. Em produção, você deve capturar essa exceção e retornar um `409 Conflict` com uma mensagem amigável.

---

## Exercício 4 — Atualização Parcial com PATCH (M05-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Adicione o schema de atualização e o endpoint PATCH para Categoria:

```python
from typing import Optional

class CategoriaUpdate(SQLModel):
    nome: Optional[str] = Field(default=None, min_length=2, max_length=60)
    descricao: Optional[str] = Field(default=None, max_length=300)


@app.patch("/categorias/{categoria_id}", response_model=Categoria)
def atualizar_categoria(
    categoria_id: int,
    categoria_update: CategoriaUpdate,
    session: Session = Depends(get_session),
):
    categoria = session.get(Categoria, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria nao encontrada.")

    dados = categoria_update.model_dump(exclude_unset=True)
    for campo, valor in dados.items():
        setattr(categoria, campo, valor)

    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return categoria
```

**Perguntas:**

a) O que `model_dump(exclude_unset=True)` faz de diferente em relação a `model_dump()`? Por que isso é importante para PATCH?

b) Faça `PATCH /categorias/1` com o payload `{"descricao": "Produtos eletrônicos em geral"}`. Apenas a descrição foi atualizada ou o nome também mudou?

c) O que aconteceria se você usasse `model_dump()` (sem `exclude_unset=True`) e o cliente enviasse apenas `{"descricao": "..."}`? O campo `nome` seria afetado?

**Respostas:**

a) `exclude_unset=True` retorna apenas os campos que foram explicitamente definidos no payload — campos não enviados são excluídos. Com `model_dump()` padrão, campos não enviados aparecem como `None`, o que poderia sobrescrever dados existentes.

b) Apenas a descrição muda — o nome permanece intacto.

c) Com `model_dump()` padrão, `nome` seria `None` no dicionário e `setattr(categoria, "nome", None)` apagaria o nome da categoria.

---

## Exercício 5 — Desafio: Tratando IntegrityError (M05-LO03)

**Tipo:** Desafio (opcional para alunos avançados)  
**Dificuldade:** Avançada

Melhore o endpoint `POST /categorias` para retornar `409 Conflict` quando o nome já existe, em vez de `500 Internal Server Error`:

```python
from sqlalchemy.exc import IntegrityError

@app.post("/categorias", response_model=Categoria, status_code=201)
def criar_categoria(
    categoria_data: CategoriaCreate,
    session: Session = Depends(get_session),
):
    categoria = Categoria.model_validate(categoria_data)
    session.add(categoria)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Ja existe uma categoria com o nome '{categoria_data.nome}'.",
        )
    session.refresh(categoria)
    return categoria
```

**Teste:** Tente criar duas categorias com o mesmo nome. Agora você deve receber `409 Conflict` com a mensagem adequada.

**Reflexão:** Por que é importante fazer `session.rollback()` antes de lançar a exceção? O que aconteceria se você não fizesse isso e tentasse usar a mesma sessão depois?

**Resposta:** Após uma `IntegrityError`, a sessão fica em um estado inválido ("in a failed transaction"). Qualquer operação subsequente na mesma sessão falharia com `InFailedSqlTransaction`. O `rollback()` limpa o estado da sessão, permitindo que ela seja reutilizada.
