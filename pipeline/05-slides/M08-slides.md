# M08 — Roteiro de Slides: Documentação Interativa com Scalar UI

**Módulo:** M08 (Conteúdo Extra)  
**Duração estimada:** 20 minutos  
**Total de slides:** 8

---

## Slide 1 — Capa

**Título:** Documentação com Scalar UI  
**Subtítulo:** Uma alternativa moderna ao Swagger UI

**Fala do instrutor:**
"Este é nosso conteúdo extra — chegamos até aqui, o que significa que tivemos um ótimo ritmo. Vamos fechar o curso com um toque de elegância: substituir a documentação Swagger padrão pelo Scalar UI, que é muito mais moderno e agradável para os consumidores da sua API."

---

## Slide 2 — Swagger UI vs Scalar UI

**Título:** Por que trocar?

**Conteúdo visual — screenshot lado a lado (ou mock):**

**Swagger UI (atual):**
- Interface densa
- Design datado
- Suporte a temas limitado

**Scalar UI:**
- Interface limpa e moderna
- Múltiplos temas (claro/escuro/personalizado)
- Detecção automática de modo escuro do SO
- Melhor organização de endpoints
- Experiência de teste aprimorada

**Fala do instrutor:**
"O Swagger UI é funcional, mas visualmente é uma ferramenta dos anos 2010. O Scalar UI foi construído do zero com experiência do desenvolvedor em mente. Para APIs públicas, a documentação é a 'vitrine' — uma interface mais cuidada comunica profissionalismo."

---

## Slide 3 — Instalação

**Título:** Adicionando o Scalar ao projeto

**Conteúdo visual:**

```bash
uv add scalar-fastapi
```

**O que é o `scalar-fastapi`:**
- Pacote oficial de integração Scalar + FastAPI
- Wrapper em torno do CDN oficial do Scalar
- Zero dependências extras além do FastAPI

**Documentação oficial:**
`scalar.com/products/api-references/integrations/fastapi`

**Fala do instrutor:**
"Um único `uv add`. O Scalar lê o mesmo `/openapi.json` que o Swagger UI usa — sua documentação existente não precisa ser reescrita."

---

## Slide 4 — Configuração

**Título:** Desabilitando Swagger, habilitando Scalar

**Conteúdo visual:**

```python
from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

app = FastAPI(
    title="Minha API REST",
    version="1.0.0",
    docs_url=None,    # ← desabilita Swagger UI
    redoc_url=None,   # ← desabilita ReDoc
)

@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
```

**Fala do instrutor:**
"É só isso. `docs_url=None` e `redoc_url=None` desabilitam as interfaces padrão. Então criamos uma nova rota `/docs` que serve o Scalar. O `include_in_schema=False` evita que essa rota apareça na própria documentação — seria um loop estranho."

---

## Slide 5 — Temas Disponíveis

**Título:** Personalizando a aparência

**Conteúdo visual:**

```python
@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
        scalar_theme="purple",
    )
```

**Temas disponíveis:**
`default` | `alternate` | `moon` | `purple` | `solarized` | `bluePlanet` | `saturn` | `kepler` | `mars` | `deepSpace`

**Destaque:**
> Sem `scalar_theme`: segue automaticamente o tema do sistema operacional

**Fala do instrutor:**
"Cada tema tem uma identidade visual diferente. `moon` é o tema escuro. `default` segue a preferência do sistema. Dependendo do contexto da API — fintech, startup, jogos — você pode escolher um tema que se alinha à identidade visual do produto."

---

## Slide 6 — Documentação Rica no OpenAPI

**Título:** Tirando o máximo do Scalar

**Conteúdo visual:**

```python
@app.post(
    "/produtos",
    tags=["Produtos"],
    summary="Criar novo produto",
    description="Cadastra um produto no catálogo.",
    responses={
        201: {"description": "Criado com sucesso"},
        409: {"description": "Nome duplicado"},
    },
    status_code=201,
)
def criar_produto(produto: ProdutoCreate):
    ...
```

```python
class ProdutoCreate(BaseModel):
    nome: str = Field(
        description="Nome do produto",
        examples=["Teclado Mecânico"]
    )
```

**Fala do instrutor:**
"O Scalar renderiza tudo que você coloca no código: tags para agrupar endpoints, summary e description para descrever cada operação, responses para documentar os códigos de status possíveis, examples para mostrar valores de exemplo nos campos. Tudo isso aparece automaticamente."

---

## Slide 7 — Comparação Final

**Título:** Swagger UI vs Scalar UI — quando usar cada um

**Conteúdo visual:**

| Cenário | Recomendação |
|---|---|
| Prototipagem rápida, uso interno | Swagger UI (zero config) |
| API pública com documentação de produto | Scalar UI |
| Equipe nova no FastAPI | Swagger UI (familiar) |
| Demonstração para cliente/parceiro | Scalar UI |
| Empresa com identidade visual definida | Scalar UI (temas customizáveis) |

**Ponto chave:**
> Ambos leem o mesmo `/openapi.json` — troca não exige reescrever documentação

**Fala do instrutor:**
"Não existe resposta universal. Para projetos internos simples, o Swagger está ótimo. Para APIs que são produtos — onde a documentação é a interface com o mundo — o Scalar agrega valor real. E a melhor notícia: você pode trocar a qualquer momento, sem alterar nada na sua documentação."

---

## Slide 8 — Encerramento do Curso

**Título:** Parabéns — você foi além do básico!

**Conteúdo visual — lista de tópicos cobertos:**

- M01: Fundamentos REST — métodos, status, princípios
- M02: UV + FastAPI — projeto moderno em minutos
- M03: Pydantic + Status — validação e contratos claros
- M04: Docker Compose — infraestrutura como código
- M05: SQLModel — CRUD com ORM elegante
- M06: Paginação — offset, Page e Cursor
- M07: Cache Redis — performance na prática
- M08: Scalar UI — documentação profissional

**Mensagem:**
> "A diferença entre um desenvolvedor júnior e um pleno não é apenas conhecer as ferramentas — é saber por que cada escolha foi feita."

**Fala do instrutor:**
"Cobrimos hoje o que muitos desenvolvedores levam meses para aprender na prática. Vocês agora têm o vocabulário, as ferramentas e os padrões para construir APIs REST de nível profissional com Python. O próximo passo é praticar — construam projetos, errem, consultem a documentação, contribuam para open source. Obrigado pela participação de vocês!"
