# M07 — Cache de Dados com Redis

**Duração estimada:** 50 minutos  
**Pré-requisitos:** M05 — Persistência de Dados com SQLModel; M04 — Infraestrutura com Docker Compose  
**Objetivos de aprendizagem:** M07-LO01, M07-LO02, M07-LO03, M07-LO04

---

## 1. Por que Cache?

Imagine um endpoint `GET /produtos/42` que é chamado 10.000 vezes por minuto. Em cada chamada, o servidor faz uma query no PostgreSQL, serializa o resultado e envia a resposta. A query pode levar 5-50ms — multiplicado por 10.000 requisições, isso é uma carga considerável no banco.

Com cache, a primeira chamada busca no banco e armazena o resultado no Redis. As chamadas seguintes pegam direto do Redis (tipicamente < 1ms). O banco "respira", a latência cai drasticamente, e o sistema aguenta muito mais carga.

### O que é o Redis?

O **Redis** (Remote Dictionary Server) é um banco de dados em memória, extremamente rápido, usado principalmente para:
- Cache de dados
- Sessões de usuário
- Filas de mensagens
- Contadores e rate limiting
- Pub/Sub

Para cache de APIs, as operações mais importantes são `GET`, `SET` (com TTL) e `DEL`.

---

## 2. Instalação e Configuração

```bash
uv add redis
```

Crie um arquivo `cache.py` na raiz do projeto:

```python
import redis
import os

# Em produção, use variável de ambiente
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

# Pool de conexões — reutiliza conexões TCP, mais eficiente
redis_client = redis.from_url(REDIS_URL, decode_responses=True)


def get_redis() -> redis.Redis:
    """
    Dependência injetável do Redis para uso nos endpoints FastAPI.
    Retorna o cliente Redis já configurado.
    """
    return redis_client
```

> **`decode_responses=True`**: faz o Redis retornar strings Python em vez de bytes. Essencial quando trabalhamos com JSON.

---

## 3. Configuração Assíncrona (Opcional — Avançado)

O FastAPI suporta código assíncrono nativamente. Para alta performance, você pode usar o cliente Redis assíncrono:

```python
import redis.asyncio as aioredis

redis_async_client = aioredis.from_url(REDIS_URL, decode_responses=True)

async def get_redis_async() -> aioredis.Redis:
    return redis_async_client
```

Para simplificar, este módulo usa a versão síncrona. Em produção de alta carga, prefira a versão `asyncio`.

---

## 4. O Padrão Cache-Aside

O **Cache-Aside** (também chamado de Lazy Loading) é o padrão mais comum para cache em APIs:

```
1. Endpoint recebe requisição
2. Verifica se o dado está no Redis (cache hit ou cache miss?)
3. Cache HIT → retorna o dado do Redis diretamente
4. Cache MISS → busca no banco de dados
5. Armazena o resultado no Redis com um TTL
6. Retorna o dado ao cliente
```

```
                    ┌───────────┐
                    │  Cliente  │
                    └─────┬─────┘
                          │ GET /produtos/42
                          ▼
                    ┌───────────┐
                    │  FastAPI  │
                    └─────┬─────┘
                          │ GET "produto:42"
                          ▼
                    ┌───────────┐
          HIT ◄─────│   Redis   │
          │         └─────┬─────┘
          │               │ MISS
          │               ▼
          │         ┌───────────┐
          │         │PostgreSQL │
          │         └─────┬─────┘
          │               │ resultado
          │               ▼
          │         SET "produto:42" resultado EX 300
          │               │
          └───────────────┼──► resposta ao cliente
```

---

## 5. Implementando Cache-Aside em um Endpoint de Leitura

```python
import json
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session
import redis
from database import get_session
from cache import get_redis
from models import Produto

app = FastAPI()

# Constantes para organizar as chaves do Redis
CACHE_TTL = 300  # 5 minutos em segundos


def make_cache_key(resource: str, id: int | str) -> str:
    """Gera chaves de cache padronizadas: 'recurso:id'"""
    return f"{resource}:{id}"


@app.get("/produtos/{produto_id}", response_model=Produto)
def get_produto(
    produto_id: int,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    cache_key = make_cache_key("produto", produto_id)

    # 1. Tentar buscar no cache
    cached = redis_client.get(cache_key)
    if cached:
        # Cache HIT — deserializa o JSON e retorna
        print(f"[CACHE HIT] {cache_key}")
        return json.loads(cached)

    # 2. Cache MISS — buscar no banco de dados
    print(f"[CACHE MISS] {cache_key}")
    produto = session.get(Produto, produto_id)
    if produto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com id {produto_id} não encontrado.",
        )

    # 3. Armazenar no cache com TTL
    produto_json = produto.model_dump_json()
    redis_client.setex(cache_key, CACHE_TTL, produto_json)

    return produto
```

### Cacheando Listas

Para listas com filtros, inclua os parâmetros na chave:

```python
@app.get("/produtos", response_model=list[Produto])
def listar_produtos(
    nome: str | None = None,
    ativo: bool = True,
    offset: int = 0,
    limit: int = 10,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    # Chave que reflete os parâmetros da consulta
    cache_key = f"produtos:list:nome={nome}:ativo={ativo}:offset={offset}:limit={limit}"

    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    from sqlmodel import select
    query = select(Produto)
    if nome:
        query = query.where(Produto.nome.contains(nome))
    if ativo is not None:
        query = query.where(Produto.ativo == ativo)
    query = query.offset(offset).limit(limit)

    produtos = session.exec(query).all()

    # Serializa lista de modelos
    redis_client.setex(
        cache_key,
        60,  # TTL menor para listas, pois mudam com mais frequência
        json.dumps([p.model_dump() for p in produtos]),
    )

    return produtos
```

> **Cuidado com chaves de cache para listas**: a estratégia de incluir todos os parâmetros funciona bem para caches pequenos, mas pode crescer indefinidamente. Em produção, considere usar hash dos parâmetros ou limitar a quais combinações você cacheia.

---

## 6. Invalidação de Cache

O cache só tem valor se estiver atualizado. Quando um produto é atualizado ou deletado, o cache correspondente deve ser invalidado.

### Estratégia 1 — Deletar a chave (mais simples e segura)

```python
from pydantic import BaseModel

class ProdutoUpdate(BaseModel):
    nome: str | None = None
    preco: float | None = None
    estoque: int | None = None
    ativo: bool | None = None


@app.patch("/produtos/{produto_id}", response_model=Produto)
def atualizar_produto(
    produto_id: int,
    produto_update: ProdutoUpdate,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    produto = session.get(Produto, produto_id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado.")

    for campo, valor in produto_update.model_dump(exclude_unset=True).items():
        setattr(produto, campo, valor)

    session.add(produto)
    session.commit()
    session.refresh(produto)

    # Invalida o cache do produto individual
    cache_key = make_cache_key("produto", produto_id)
    redis_client.delete(cache_key)

    # Invalida caches de listas (use padrão de keys)
    for key in redis_client.scan_iter("produtos:list:*"):
        redis_client.delete(key)

    return produto


@app.delete("/produtos/{produto_id}", status_code=204)
def deletar_produto(
    produto_id: int,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    produto = session.get(Produto, produto_id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado.")

    session.delete(produto)
    session.commit()

    # Invalida o cache
    redis_client.delete(make_cache_key("produto", produto_id))

    # Invalida listas
    for key in redis_client.scan_iter("produtos:list:*"):
        redis_client.delete(key)

    return None
```

### Estratégia 2 — Atualizar o cache (write-through)

Em vez de deletar, você pode atualizar o cache com o novo valor. Isso evita um cache miss subsequente:

```python
# Após o commit:
produto_atualizado = session.get(Produto, produto_id)
redis_client.setex(
    make_cache_key("produto", produto_id),
    CACHE_TTL,
    produto_atualizado.model_dump_json(),
)
```

> **Quando usar cada estratégia:**
> - **Delete (invalidação)**: mais simples e sempre correto. Preferível quando a leitura imediatamente após a escrita não é crítica.
> - **Write-through**: garante que o cache está sempre atualizado, mas adiciona complexidade. Use quando leituras frequentes imediatamente após escritas são esperadas.

---

## 7. Usando `scan_iter` com Cuidado

O comando `redis_client.scan_iter("padrão:*")` busca todas as chaves que correspondem ao padrão. Isso é útil para invalidar grupos de chaves (como todas as listas de produtos), mas tem alguns cuidados:

- **Não use `KEYS "padrão:*"`** em produção — ele bloqueia o Redis enquanto escaneia todas as chaves.
- **`scan_iter` é seguro** — usa o comando `SCAN` internamente, que percorre as chaves de forma incremental sem bloquear.
- Em sistemas com milhões de chaves, mesmo `SCAN` pode ser lento. Nesse caso, prefira estratégias de invalidação baseadas em prefixos e TTL curto.

---

## 8. Trade-offs e Estratégias de TTL

O TTL (Time To Live) define por quanto tempo o dado fica cacheado antes de ser automaticamente expirado pelo Redis.

| Tipo de dado | TTL recomendado | Justificativa |
|---|---|---|
| Detalhes de produto (raramente muda) | 5-30 minutos | Baixa volatilidade |
| Lista de produtos com filtros | 1-5 minutos | Pode mudar com inserções |
| Dados do usuário logado | 15-60 minutos | Sensível, mas estável por sessão |
| Resultados de busca | 1-2 minutos | Alta variabilidade |
| Dados de configuração do sistema | 1-24 horas | Muito raramente muda |

### Consistência vs Performance

O principal trade-off do cache é: **dados mais frescos vs. menos carga no banco**.

- TTL muito longo → mais performance, mas dado pode ficar desatualizado por mais tempo.
- TTL muito curto → dado mais fresco, mas mais queries ao banco (reduz o benefício do cache).
- Invalidação explícita (na escrita) → melhor dos dois mundos, mas requer implementação cuidadosa.

> **Regra prática:** Comece com TTL de 5 minutos para a maioria dos dados. Ajuste com base em métricas reais de uso — quantas leituras por escrita existe para cada recurso?

### Race Condition no Cache-Aside

O padrão Cache-Aside tem uma **race condition** conhecida: entre o momento do cache miss e o armazenamento do resultado no Redis, múltiplas requisições simultâneas para o mesmo recurso podem todas ir ao banco de dados. Em um sistema com alta concorrência, isso significa que 10, 100 ou mais requisições podem consultar o banco ao mesmo tempo antes que qualquer uma delas popule o cache.

Para a maioria dos casos de uso, isso não é um problema — o TTL garante que, após a primeira resposta, as requisições subsequentes serão servidas pelo cache. Mas se você precisa de proteção absoluta contra essa race condition, existem padrões avançados:

- **Lock distribuído com Redis**: use `SET resource_key lock_value NX EX timeout` para garantir que apenas uma requisição consulta o banco por vez. As demais aguardam e leem do cache populado.
- **Cache-aside com stale-while-revalidate**: retorna o dado stale (se existir) enquanto uma tarefa em background atualiza o cache.

Esses padrões são avançados e geralmente desnecessários para APIs de pequeno e médio porte.

### Race Condition no Cache-Aside

O padrão Cache-Aside tem uma **race condition** conhecida: entre o momento do cache miss e o armazenamento do resultado no Redis, múltiplas requisições simultâneas para o mesmo recurso podem todas ir ao banco de dados. Em um sistema com alta concorrência, isso significa que 10, 100 ou mais requisições podem consultar o banco ao mesmo tempo antes que qualquer uma delas popule o cache.

Para a maioria dos casos de uso, isso não é um problema — o TTL garante que, após a primeira resposta, as requisições subsequentes serão servidas pelo cache. Mas se você precisa de proteção absoluta contra essa race condition, existem padrões avançados:

- **Lock distribuído com Redis**: use `SET resource_key lock_value NX EX timeout` para garantir que apenas uma requisição consulta o banco por vez. As demais aguardam e leem do cache populado.
- **Cache-aside com stale-while-revalidate**: retorna o dado stale (se existir) enquanto uma tarefa em background atualiza o cache.

Esses padrões são avançados e geralmente desnecessários para APIs de pequeno e médio porte.

---

## 9. Estrutura Final

```
minha-api/
├── docker-compose.yml
├── pyproject.toml
├── main.py
├── database.py
├── cache.py             ← cliente Redis e dependência injetável
└── models.py
```

---

## Resumo do Módulo

- Cache Redis reduz drasticamente a carga no banco em endpoints de leitura frequentes.
- O padrão Cache-Aside: verifique o cache primeiro → cache miss → busque no banco → armazene com TTL.
- Use `redis.from_url()` com pool de conexões e injete via `Depends(get_redis)`.
- Invalide o cache nos endpoints de escrita para garantir consistência dos dados.
- Use `scan_iter` (nunca `KEYS`) para invalidar grupos de chaves por padrão.
- TTL é o principal mecanismo de controle do trade-off consistência vs. performance.
- Listas cacheadas exigem atenção especial na chave (incluir todos os parâmetros) e TTL mais curto.
