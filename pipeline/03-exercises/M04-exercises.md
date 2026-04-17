# M04 — Exercícios: Infraestrutura Local com Docker Compose

**Módulo:** M04 — Infraestrutura Local com Docker Compose  
**Objetivos cobertos:** M04-LO01, M04-LO02, M04-LO03

---

## Exercício 1 — Criando o docker-compose.yml (M04-LO01)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Na raiz do seu projeto FastAPI, crie o arquivo `docker-compose.yml` com os serviços PostgreSQL e Redis conforme o módulo:

```yaml
services:
  postgres:
    image: postgres:18
    container_name: api_postgres
    environment:
      POSTGRES_USER: api_user
      POSTGRES_PASSWORD: api_password
      POSTGRES_DB: api_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U api_user -d api_db"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:latest
    container_name: api_redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

volumes:
  postgres_data:
  redis_data:
```

Suba os serviços:
```bash
docker compose up -d
```

**Perguntas após a execução:**

a) Na primeira vez que você executa `docker compose up -d`, o que acontece antes de os containers iniciarem? Observe o terminal.

b) Execute `docker compose ps`. O status dos dois serviços mostra `(healthy)`? Se não, aguarde alguns segundos e repita.

c) O que é um "volume nomeado" e por que ele é preferível a um "bind mount" (mapear um diretório local) para dados de banco de dados?

**Respostas:**

a) O Docker verifica se as imagens existem localmente. Se não existirem, baixa do Docker Hub. Você vê mensagens como `Pulling postgres...` e `Pulling redis...`.

b) O status `(healthy)` pode levar alguns segundos para aparecer após o `up -d`, pois o healthcheck precisa de algumas execuções bem-sucedidas. É normal.

c) Volumes nomeados são gerenciados pelo Docker em um local interno do sistema — não dependem do caminho do diretório do projeto. São mais portáveis e seguros para dados de banco. Bind mounts dependem de caminhos absolutos e podem causar problemas de permissão em diferentes sistemas operacionais.

---

## Exercício 2 — Gerenciando o Ciclo de Vida dos Serviços (M04-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Execute os seguintes comandos e observe o comportamento:

**a)** Ver os logs do PostgreSQL:
```bash
docker compose logs postgres
```
O que você vê? Identifique a linha que confirma que o banco está pronto para aceitar conexões.

**b)** Seguir os logs do Redis em tempo real:
```bash
docker compose logs -f redis
```
Pressione `Ctrl+C` para parar. O que aconteceu com o serviço quando você pressionou `Ctrl+C`?

**c)** Parar os serviços sem remover:
```bash
docker compose stop
docker compose ps
```
Qual o status dos containers após o `stop`?

**d)** Reiniciar os serviços:
```bash
docker compose start
docker compose ps
```
Os dados que existiam antes ainda estão lá? Como você pode verificar?

**e)** Remover os containers (mas não os volumes):
```bash
docker compose down
docker compose ps
```
Execute `docker compose up -d` novamente. Os dados do banco ainda existem? Por quê?

**Respostas:**

a) Procure por `database system is ready to accept connections` nos logs.

b) O `Ctrl+C` apenas para o comando `logs -f` — o serviço Redis continua rodando normalmente.

c) Status `Exited` — os containers existem mas estão parados.

d) Sim — os dados persistem porque estão nos volumes, não no container em si.

e) Sim — `down` remove os containers mas preserva os volumes nomeados. Os dados sobrevivem porque o volume `postgres_data` não foi removido.

---

## Exercício 3 — Verificando a Conectividade com PostgreSQL (M04-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica a Intermediária

Com os serviços rodando, verifique a conexão com o PostgreSQL de duas formas:

**Forma 1: Via psql dentro do container**
```bash
docker compose exec postgres psql -U api_user -d api_db
```

Dentro do psql, execute:
```sql
SELECT version();
\l           -- lista bancos de dados
\q           -- sai do psql
```

**Forma 2: Via Python com psycopg2**

Adicione a dependência:
```bash
uv add psycopg2-binary
```

Crie um arquivo `test_db.py`:
```python
import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="api_db",
        user="api_user",
        password="api_password",
    )
    print("Conexao com PostgreSQL bem-sucedida!")
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    versao = cursor.fetchone()
    print(f"Versao do PostgreSQL: {versao[0]}")
    conn.close()
except psycopg2.OperationalError as e:
    print(f"Erro ao conectar: {e}")
```

Execute:
```bash
uv run python test_db.py
```

**Perguntas:**

a) O que acontece se você alterar a porta no script Python para `5433` (porta errada)? Qual erro é exibido?

b) O que acontece se você rodar o script com os containers parados (`docker compose stop`)?

---

## Exercício 4 — Verificando a Conectividade com Redis (M04-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Adicione a dependência:
```bash
uv add redis
```

Crie `test_redis.py`:
```python
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

try:
    pong = r.ping()
    print(f"Conexao com Redis: {'OK' if pong else 'FALHOU'}")

    # Testar operacoes basicas
    r.set("chave_teste", "valor de exemplo", ex=60)  # expira em 60 segundos
    valor = r.get("chave_teste")
    print(f"Valor armazenado: {valor}")

    ttl = r.ttl("chave_teste")
    print(f"TTL restante: {ttl} segundos")

except redis.ConnectionError as e:
    print(f"Erro ao conectar ao Redis: {e}")
```

Execute:
```bash
uv run python test_redis.py
```

**Perguntas:**

a) O que é TTL (Time To Live)? Por que ele é importante no contexto de cache?

b) O que acontece com o valor armazenado após o TTL expirar? Como você poderia verificar isso?

c) Execute o script, aguarde 60 segundos e execute novamente. O que muda?

**Respostas:**

a) TTL é o tempo de vida de uma chave no Redis. Após o TTL, o Redis apaga automaticamente a chave. No contexto de cache, é fundamental para garantir que dados desatualizados não fiquem cacheados indefinidamente.

b) O Redis apaga a chave automaticamente. Para verificar, aguarde o TTL expirar e execute `r.get("chave_teste")` — retornará `None`.

---

## Exercício 5 — Desafio: Variáveis de Ambiente no docker-compose.yml (M04-LO01)

**Tipo:** Desafio (opcional para alunos avançados)  
**Dificuldade:** Avançada

Em vez de colocar as credenciais diretamente no `docker-compose.yml`, use um arquivo `.env`:

1. Crie um arquivo `.env` na raiz do projeto:
```
POSTGRES_USER=api_user
POSTGRES_PASSWORD=api_password
POSTGRES_DB=api_db
```

2. Modifique o `docker-compose.yml` para usar as variáveis:
```yaml
services:
  postgres:
    image: postgres:18
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
```

3. Execute `docker compose up -d` e verifique que tudo continua funcionando.

4. Adicione `.env` ao `.gitignore`:
```
echo ".env" >> .gitignore
```

**Pergunta:** Por que essa abordagem é mais segura do que colocar as credenciais diretamente no `docker-compose.yml`? Em qual situação ela ainda seria insegura?

**Resposta:** Separa as credenciais do código — o `docker-compose.yml` pode ser commitado sem expor senhas. Ainda seria insegura se você acidentalmente commitar o arquivo `.env` junto (por isso o `.gitignore` é essencial) ou se compartilhar o arquivo `.env` por canais não seguros.
