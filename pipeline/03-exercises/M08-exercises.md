# M08 — Exercícios: Documentação Interativa com Scalar UI (Conteúdo Extra)

**Módulo:** M08 — Documentação Interativa com Scalar UI  
**Objetivos cobertos:** M08-LO01, M08-LO02, M08-LO03

---

## Exercício 1 — Substituindo o Swagger UI pelo Scalar UI (M08-LO01)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Instale a biblioteca:

```bash
uv add scalar-fastapi
```

Adapte o `main.py` para desabilitar a documentação padrão e ativar o Scalar UI:

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from database import create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    title="Minha API REST",
    description="API desenvolvida no minicurso de Web APIs REST com FastAPI.",
    version="1.0.0",
    lifespan=lifespan,
    docs_url=None,    # desabilita Swagger UI
    redoc_url=None,   # desabilita ReDoc
)


@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
```

**Tarefas:**

a) Acesse `http://127.0.0.1:8000/docs`. A interface é diferente do Swagger UI que você conhecia? Descreva as diferenças visuais que você percebe.

b) Tente acessar `http://127.0.0.1:8000/redoc`. O que acontece agora?

c) Acesse `http://127.0.0.1:8000/openapi.json`. Esse endpoint ainda funciona? Por quê?

d) Teste um endpoint através do Scalar UI. A experiência de "Try it out" é diferente do Swagger?

**Respostas:**

b) Retorna `404 Not Found` — o ReDoc foi desabilitado com `redoc_url=None`.

c) Sim, ainda funciona — desabilitamos apenas as interfaces de documentação, não o schema OpenAPI em si (que o Scalar usa para renderizar a interface).

---

## Exercício 2 — Personalizando Temas do Scalar (M08-LO02)

**Tipo:** Exploração guiada  
**Dificuldade:** Básica

Experimente os diferentes temas disponíveis no Scalar UI. Modifique a rota `/docs` para testar cada um:

```python
@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
        scalar_theme="purple",  # tente: default, moon, purple, solarized, kepler, mars
    )
```

**Tarefas:**

a) Teste pelo menos 3 temas diferentes. Qual você preferiu? Por quê?

b) O tema `moon` é o tema escuro. O Scalar também detecta automaticamente o modo escuro do sistema operacional? (Dica: sem especificar `scalar_theme`, mude o tema do seu SO e veja o que acontece.)

c) Qual tema você escolheria para uma API de um banco ou fintech? E para uma API de uma startup de tecnologia? Justifique do ponto de vista de design.

---

## Exercício 3 — Enriquecendo a Documentação (M08-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Melhore a documentação da sua API adicionando metadados ricos que aparecem tanto no Swagger quanto no Scalar:

**a) Adicione tags com descrição à aplicação:**

```python
tags_metadata = [
    {
        "name": "Produtos",
        "description": "Operações de gerenciamento de produtos do catálogo.",
    },
    {
        "name": "Categorias",
        "description": "Operações de gerenciamento de categorias.",
    },
    {
        "name": "Health",
        "description": "Verificação de saúde da aplicação.",
    },
]

app = FastAPI(
    title="Minha API REST",
    description="""
## Sobre esta API

API desenvolvida no minicurso **Desenvolvimento de Web APIs REST - Indo além do Básico**.

## Autenticação

Esta API não requer autenticação (demonstração).

## Rate Limiting

Não há limite de requisições nesta versão de demonstração.
    """,
    version="1.0.0",
    openapi_tags=tags_metadata,
    docs_url=None,
    redoc_url=None,
)
```

**b) Adicione tags, summary e responses aos endpoints:**

```python
@app.post(
    "/produtos",
    status_code=201,
    response_model=Produto,
    tags=["Produtos"],
    summary="Criar novo produto",
    description="Cadastra um novo produto no catálogo. O produto é criado com `ativo=True` por padrão.",
    responses={
        201: {"description": "Produto criado com sucesso"},
        422: {"description": "Dados de entrada inválidos"},
        409: {"description": "Produto com este nome já existe"},
    },
)
def criar_produto(produto_data: ProdutoCreate, session: Session = Depends(get_session)):
    ...
```

**Tarefas:**

a) Após adicionar as tags, observe no Scalar UI como os endpoints ficam agrupados. Essa organização muda a sua percepção da API?

b) Adicione `examples` a um campo do modelo `ProdutoCreate`. Os exemplos aparecem no Scalar UI?

c) Adicione uma docstring a um endpoint. Ela aparece na documentação? Onde?

---

## Exercício 4 — Comparação Crítica (M08-LO03)

**Tipo:** Análise comparativa  
**Dificuldade:** Básica a Intermediária

Responda às seguintes questões de comparação:

**a)** Qual das duas ferramentas (Swagger UI ou Scalar UI) você usaria para uma API pública que será consumida por desenvolvedores externos à sua empresa? Justifique.

**Resposta esperada:** Scalar UI — pela estética moderna, melhor organização e experiência de usuário mais profissional. A documentação é a "vitrine" da API para desenvolvedores externos; um Scalar bem configurado transmite mais qualidade e cuidado com o produto.

**b)** Em qual cenário o Swagger UI seria a escolha mais pragmática?

**Resposta esperada:** Em projetos internos simples, MVPs, ou quando zero configuração adicional é o critério mais importante. O Swagger UI vem 100% gratuito e zero-config com FastAPI — para prototipagem rápida, a diferença visual não justifica o tempo de configuração adicional.

**c)** Ambos, Swagger UI e Scalar UI, leem o mesmo arquivo `openapi.json` gerado pelo FastAPI. O que isso significa para quem documenta a API?

**Resposta esperada:** Significa que você escreve a documentação uma única vez (nos modelos, endpoints e metadados do FastAPI) e ela aparece automaticamente em qualquer interface que suporte OpenAPI. Trocar de Swagger para Scalar (ou para Redoc, ou para qualquer outra ferramenta compatível) não requer reescrever a documentação.

---

## Exercício 5 — Desafio: Customização Avançada (M08-LO02)

**Tipo:** Desafio (opcional para alunos avançados)  
**Dificuldade:** Avançada

O Scalar permite customizações mais avançadas via configuração JavaScript. Pesquise na [documentação oficial do Scalar](https://scalar.com/products/api-references/integrations/fastapi) e tente:

a) Adicionar um servidor de staging à lista de servidores disponíveis na interface.

b) Configurar a interface para começar com todos os endpoints recolhidos (collapsed).

c) Adicionar um link para o repositório GitHub da API.

**Dica:** Algumas dessas configurações podem ser passadas como parâmetros adicionais para `get_scalar_api_reference()`. Para configurações mais avançadas, pode ser necessário injetar JavaScript personalizado.
