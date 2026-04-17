# M03 — Roteiro de Slides: Validação de Dados com Pydantic e Controle de Status HTTP

**Módulo:** M03  
**Duração estimada:** 30 minutos  
**Total de slides:** 12

---

## Slide 1 — Capa

**Título:** Validação de Dados com Pydantic e Controle de Status HTTP  
**Subtítulo:** Nunca confie nos dados do cliente

**Fala do instrutor:**
"'Nunca confie nos dados do cliente' é uma das regras mais importantes do desenvolvimento backend. Dados podem vir incompletos, com tipos errados, maliciosos. O Pydantic nos ajuda a definir contratos claros sobre o que esperamos — e o FastAPI nos ajuda a comunicar corretamente o resultado de cada operação via códigos de status HTTP."

---

## Slide 2 — O Problema sem Validação

**Título:** O que acontece sem validação?

**Conteúdo visual — código problemático:**
```python
@app.post("/produtos")
def criar_produto(dados: dict):
    # E se 'preco' for uma string? Ou negativo?
    # E se 'nome' não existir?
    salvar_no_banco(dados)  # erro aqui, horas depois, difícil rastrear
```

**Pontos:**
- Erros de tipo em runtime (difíceis de rastrear)
- Dados inválidos persistidos no banco
- Mensagens de erro pouco informativas para o cliente
- Possíveis vulnerabilidades de segurança

**Fala do instrutor:**
"Sem validação, você aceita qualquer coisa e trata os erros tarde — quando já está dentro da lógica de negócio ou no banco. O Pydantic move a validação para a entrada, antes de qualquer processamento. Erro detectado cedo é erro barato."

---

## Slide 3 — BaseModel: O Contrato de Dados

**Título:** Definindo schemas com BaseModel

**Conteúdo visual:**

```python
from pydantic import BaseModel

class ProdutoCreate(BaseModel):
    nome: str
    preco: float
    estoque: int
    ativo: bool = True  # valor padrão
```

**O FastAPI com esse modelo:**
- Lê o corpo JSON da requisição
- Converte e valida os campos
- Em caso de erro: retorna 422 automaticamente
- Em caso de sucesso: entrega um objeto Python validado

**Fala do instrutor:**
"Um modelo Pydantic é uma classe Python com anotações de tipo. Você declara o que espera, e o Pydantic garante. Se alguém mandar `preco: 'não é um número'`, o FastAPI retorna automaticamente um 422 com detalhes do campo que falhou — sem você escrever uma linha de código de validação."

---

## Slide 4 — Usando o Modelo no Endpoint

**Título:** Do modelo ao endpoint

**Conteúdo visual:**

```python
@app.post("/produtos", status_code=201)
def criar_produto(produto: ProdutoCreate):
    # 'produto' chegou aqui já validado
    return {
        "mensagem": "Produto criado!",
        "produto": produto.model_dump()
    }
```

**O que acontece com dados inválidos:**
```json
{
  "detail": [
    {
      "type": "float_parsing",
      "loc": ["body", "preco"],
      "msg": "Input should be a valid number"
    }
  ]
}
```

**Fala do instrutor:**
"O parâmetro `produto: ProdutoCreate` no endpoint é tudo que você precisa. O FastAPI vê o tipo, sabe que deve ler o body como JSON e validar. Se der certo, sua função recebe o objeto Pydantic limpo. Se falhar, o FastAPI mesmo retorna o 422 com um array detalhando cada erro de campo."

---

## Slide 5 — Validações com Field

**Título:** Restrições declarativas com Field

**Conteúdo visual:**

```python
from pydantic import BaseModel, Field

class ProdutoCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    preco: float = Field(gt=0, description="Preço em R$")
    estoque: int = Field(ge=0)
    categoria: str = Field(
        default="geral",
        pattern=r"^[a-z_]+$"
    )
```

**Tabela resumo:**
| Parâmetro | Significado |
|---|---|
| `gt` / `ge` | Maior que / Maior ou igual |
| `lt` / `le` | Menor que / Menor ou igual |
| `min_length` / `max_length` | Para strings |
| `pattern` | Regex |

**Fala do instrutor:**
"O `Field` adiciona restrições sem precisar de código imperativo. `gt=0` significa 'greater than zero' — o preço não pode ser negativo nem zero. `ge=0` é 'greater than or equal' — o estoque pode ser zero. Esses erros de validação são retornados automaticamente com o 422, e as restrições aparecem na documentação OpenAPI."

---

## Slide 6 — Validadores Customizados

**Título:** @field_validator — quando Field não é suficiente

**Conteúdo visual:**

```python
from pydantic import BaseModel, field_validator

class UsuarioCreate(BaseModel):
    email: str
    senha: str = Field(min_length=8)

    @field_validator("email")
    @classmethod
    def email_valido(cls, v: str) -> str:
        if "@" not in v:
            raise ValueError("E-mail inválido.")
        return v.lower()

    @field_validator("senha")
    @classmethod
    def senha_forte(cls, v: str) -> str:
        if not any(c.isdigit() for c in v):
            raise ValueError("Senha precisa de ao menos um número.")
        return v
```

**Fala do instrutor:**
"Quando as restrições simples do Field não cobrem a lógica de negócio, usamos o `@field_validator`. É um método de classe que recebe o valor e pode: validar (raise ValueError) ou transformar (retornar o valor modificado). Veja que o `email_valido` também normaliza o e-mail para minúsculas — validação e transformação em um lugar só."

---

## Slide 7 — @model_validator: Validação entre Campos

**Título:** Validando relações entre campos

**Conteúdo visual:**

```python
from pydantic import model_validator

class Evento(BaseModel):
    data_inicio: str
    data_fim: str

    @model_validator(mode="after")
    def datas_validas(self) -> "Evento":
        if self.data_fim <= self.data_inicio:
            raise ValueError(
                "data_fim deve ser posterior a data_inicio."
            )
        return self
```

**Destaque:**
> Use `mode="after"` para acessar campos já validados.

**Fala do instrutor:**
"O `@field_validator` valida um campo isolado. Mas e se a validação depende de dois campos — como garantir que a data de saída é depois da data de entrada? Para isso, usamos o `@model_validator` com `mode='after'` — que roda após todos os campos serem validados individualmente."

---

## Slide 8 — response_model: Controlando a Saída

**Título:** Filtrando dados sensíveis com response_model

**Conteúdo visual:**

```python
class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str  # ← campo sensível

class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: str
    # 'senha' intencionalmente ausente

@app.post("/usuarios",
          response_model=UsuarioResponse,
          status_code=201)
def criar_usuario(usuario: UsuarioCreate):
    novo = {"id": 1, **usuario.model_dump()}
    return novo  # senha presente aqui...
                 # mas filtrada pelo response_model
```

**Fala do instrutor:**
"O `response_model` garante que mesmo se você retornar um objeto com a senha, ela não vai aparecer na resposta. O FastAPI filtra automaticamente. Isso é essencial para segurança — não deixe campos sensíveis vazarem na resposta acidentalmente."

---

## Slide 9 — Definindo o Status HTTP Padrão

**Título:** Comunicando o resultado corretamente

**Conteúdo visual:**

```python
from fastapi import status

# Status estático: sempre 201 ao criar
@app.post("/produtos",
          status_code=status.HTTP_201_CREATED)
def criar_produto(produto: ProdutoCreate):
    ...

# Status estático: sempre 204 ao deletar
@app.delete("/produtos/{id}",
            status_code=status.HTTP_204_NO_CONTENT)
def deletar_produto(id: int):
    ...
```

**Dica:** Use as constantes `status.HTTP_xxx` — mais legível que números mágicos

**Fala do instrutor:**
"O `status_code` no decorator define o código padrão de sucesso. POST que cria algo deve retornar 201, não 200. DELETE bem-sucedido deve retornar 204 — sem corpo de resposta. Usar as constantes `status.HTTP_201_CREATED` em vez de `201` torna o código mais legível e auto-documentado."

---

## Slide 10 — Status HTTP Dinâmico com Response

**Título:** Variando o status em runtime

**Conteúdo visual:**

```python
from fastapi import Response, status

@app.post("/usuarios",
          status_code=status.HTTP_201_CREATED)
def criar_usuario(
    usuario: UsuarioCreate,
    response: Response     # ← injetado automaticamente
):
    if email_existe(usuario.email):
        response.status_code = status.HTTP_200_OK
        return {"mensagem": "Usuário já existe", ...}

    # ...cria o usuário
    return novo_usuario  # 201 (padrão do decorator)
```

**Fala do instrutor:**
"E quando o status varia por lógica de negócio? Injetamos o objeto `Response` como parâmetro. Ao modificar `response.status_code`, alteramos o HTTP status da resposta sem mudar o body. Isso é mais elegante que criar dois endpoints diferentes para o mesmo recurso."

---

## Slide 11 — HTTPException e JSONResponse

**Título:** Retornando erros estruturados

**Conteúdo visual:**

```python
from fastapi import HTTPException
from fastapi.responses import JSONResponse

# Forma idiomática — schema padrão {"detail": "..."}
raise HTTPException(
    status_code=404,
    detail="Produto não encontrado."
)

# Forma customizada — qualquer estrutura JSON
return JSONResponse(
    status_code=409,
    content={
        "codigo": "EMAIL_DUPLICADO",
        "mensagem": "Este e-mail já existe.",
        "campo": "email",
    }
)
```

**Fala do instrutor:**
"Use `HTTPException` para 99% dos casos — simples, idiomático, bem integrado ao FastAPI. Use `JSONResponse` quando sua API tem um contrato de erros customizado — tipo um campo `codigo` de erro de negócio. Nunca retorne 200 com um campo `sucesso: false` no body — isso é anti-padrão."

---

## Slide 12 — Resumo e Próximos Passos

**Título:** Resumo do módulo

**Conteúdo:**
- `BaseModel` define e valida dados de entrada
- `Field` adiciona restrições declarativas (tamanho, faixa, regex)
- `@field_validator` e `@model_validator` para regras customizadas
- `response_model` filtra a saída, evitando vazar dados sensíveis
- `status_code` no decorator define o padrão; `Response` permite variar
- `HTTPException` para erros simples; `JSONResponse` para erros customizados

**Próximos módulos:**
> M04: Subindo PostgreSQL e Redis com Docker Compose  
> M05: Persistência com SQLModel (após M04)

**Fala do instrutor:**
"Agora temos uma API que valida o que entra e comunica corretamente o que saiu. No próximo módulo, vamos configurar a infraestrutura de banco de dados usando Docker — sem instalar nada diretamente na máquina. Quem já tem o Docker Desktop instalado?"
