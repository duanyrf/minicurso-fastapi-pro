# M08 — Documentação Interativa com Scalar UI (Conteúdo Extra)

**Duração estimada:** 20 minutos  
**Pré-requisitos:** M02 — Ambiente de Desenvolvimento com UV e FastAPI  
**Objetivos de aprendizagem:** M08-LO01, M08-LO02, M08-LO03  
**Observação:** Este módulo é conteúdo extra — ministrado quando há tempo disponível.

---

## 1. O Problema com o Swagger UI Padrão

O FastAPI gera automaticamente documentação Swagger UI em `/docs`. Funcional? Sim. Bonita e moderna? Nem sempre. O Swagger UI é datado visualmente e não oferece a melhor experiência para desenvolvedores que precisam explorar e testar APIs.

O **Scalar** é uma alternativa moderna que oferece:
- Interface limpa, responsiva e esteticamente superior.
- Suporte a múltiplos temas (claro, escuro, personalizado).
- Melhor organização de endpoints por tags.
- Experiência de testes interativos aprimorada.
- Integração nativa com o OpenAPI schema gerado pelo FastAPI.

---

## 2. Instalação

```bash
uv add scalar-fastapi
```

A biblioteca `scalar-fastapi` é o pacote oficial de integração do Scalar com FastAPI.

Documentação oficial: https://scalar.com/products/api-references/integrations/fastapi

---

## 3. Configuração: Desabilitando o Swagger Padrão e Habilitando o Scalar

### Passo 1 — Desabilitar a documentação padrão do FastAPI

Na criação da instância `FastAPI`, defina `docs_url=None` e `redoc_url=None`:

```python
from fastapi import FastAPI

app = FastAPI(
    title="Minha API",
    description="API de exemplo com Scalar UI",
    version="1.0.0",
    docs_url=None,    # Desabilita o Swagger UI padrão em /docs
    redoc_url=None,   # Desabilita o ReDoc padrão em /redoc
)
```

### Passo 2 — Adicionar a rota do Scalar

```python
from scalar_fastapi import get_scalar_api_reference

@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
```

- `include_in_schema=False`: evita que esta rota aparece na própria documentação (evitaria loop).
- `openapi_url=app.openapi_url`: aponta para o schema OpenAPI JSON gerado automaticamente pelo FastAPI (padrão: `/openapi.json`).

### Código completo (main.py)

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="Minha API REST",
    description="""
    API desenvolvida durante o minicurso **Desenvolvimento de Web APIs REST**.

    ## Funcionalidades
    - Gerenciamento de produtos
    - Categorias de produtos
    - Paginação de resultados
    """,
    version="1.0.0",
    lifespan=lifespan,
    docs_url=None,
    redoc_url=None,
)


@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )


@app.get("/")
def root():
    return {"message": "API online. Documentacao em /docs"}
```

Acesse `http://127.0.0.1:8000/docs` e veja o Scalar UI no lugar do Swagger.

---

## 4. Personalizando o Scalar UI

O `get_scalar_api_reference` aceita diversos parâmetros de customização:

```python
@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
        scalar_theme="purple",          # tema de cor: default, alternate, moon,
                                        # purple, solarized, bluePlanet, saturn,
                                        # kepler, mars, deepSpace, none
        scalar_favicon_url="https://exemplo.com/favicon.ico",
        scalar_js_url="https://cdn.jsdelivr.net/npm/@scalar/api-reference",
    )
```

### Tema escuro vs. claro

O Scalar detecta automaticamente a preferência do sistema operacional (modo claro/escuro). Você também pode forçar um tema específico com o parâmetro `scalar_theme`.

---

## 5. Mantendo o /openapi.json Acessível

Algumas ferramentas (Postman, Insomnia, geradores de cliente) precisam do schema OpenAPI JSON diretamente. O FastAPI ainda o expõe em `/openapi.json` mesmo com `docs_url=None`. Se quiser desabilitá-lo também (em produção), adicione `openapi_url=None` na instância FastAPI — mas cuidado: o Scalar precisa dele para funcionar!

---

## 6. Comparação Swagger UI vs Scalar UI

| Critério | Swagger UI | Scalar UI |
|---|---|---|
| Aparência visual | Funcional, datada | Moderna, clean |
| Suporte a temas | Limitado | Múltiplos temas built-in |
| Performance | Boa | Muito boa (renderização mais rápida) |
| Experiência de teste de endpoints | Padrão | Aprimorada |
| Customização | Limitada | Alta |
| Suporte a modo escuro | Não nativo | Nativo (segue preferência do SO) |
| Adoção no mercado | Muito alta | Crescente |
| Integração com FastAPI | Nativa (zero config) | Requer uma rota extra |

### Quando usar o Swagger UI?

- Em projetos onde a documentação padrão é suficiente e você quer zero configuração adicional.
- Quando sua equipe já está habituada ao Swagger e a mudança não agrega valor significativo.

### Quando usar o Scalar UI?

- Quando a documentação é um artefato de produto importante (APIs públicas, SDKs).
- Quando você quer impressionar parceiros ou clientes com uma documentação mais profissional.
- Quando a equipe prefere uma interface mais moderna para o dia a dia de desenvolvimento.

---

## 7. Adicionando Exemplos e Descrições Ricas

O Scalar renderiza a documentação OpenAPI do FastAPI — quanto mais rica for a informação que você coloca no código, melhor fica a documentação:

```python
from pydantic import BaseModel, Field

class ProdutoCreate(BaseModel):
    nome: str = Field(
        description="Nome do produto",
        examples=["Teclado Mecânico", "Monitor 4K"],
    )
    preco: float = Field(
        description="Preço em reais (R$)",
        gt=0,
        examples=[299.90, 2499.00],
    )


@app.post(
    "/produtos",
    status_code=201,
    summary="Criar novo produto",
    description="""
    Cadastra um novo produto no sistema.

    O produto é criado com `ativo=True` por padrão.
    """,
    tags=["Produtos"],
    responses={
        201: {"description": "Produto criado com sucesso"},
        422: {"description": "Dados de entrada inválidos"},
        409: {"description": "Produto com este nome já existe"},
    },
)
def criar_produto(produto: ProdutoCreate):
    ...
```

Tudo isso aparece no Scalar (e no Swagger) automaticamente.

---

## Resumo do Módulo

- O Scalar UI é uma alternativa moderna ao Swagger UI, com melhor visual e experiência.
- Configure com `uv add scalar-fastapi`, desabilite `docs_url=None` no FastAPI e adicione uma rota `/docs` com `get_scalar_api_reference()`.
- O Scalar lê o mesmo schema OpenAPI JSON gerado pelo FastAPI — tudo que você documenta no código aparece no Scalar automaticamente.
- Múltiplos temas estão disponíveis via parâmetro `scalar_theme`.
- Swagger UI ainda é a escolha mais comum para projetos simples; Scalar UI brilha em APIs públicas e documentação de produto.
