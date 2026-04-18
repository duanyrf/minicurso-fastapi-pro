# M04 — Infraestrutura Local com Docker Compose

**Duração estimada:** 20 minutos  
**Pré-requisitos:** M02 — Ambiente de Desenvolvimento com UV e FastAPI  
**Objetivos de aprendizagem:** M04-LO01, M04-LO02, M04-LO03

---

## 1. Por que Docker para Infraestrutura de Desenvolvimento?

Instalar PostgreSQL e Redis diretamente na sua máquina funciona, mas traz problemas clássicos:

- Conflitos de versão quando múltiplos projetos precisam de versões diferentes.
- Configuração diferente entre a máquina do desenvolvedor, a máquina do colega e o servidor de produção.
- Esquecimento de remover serviços que ficam rodando desnecessariamente.
- "Funciona na minha máquina" — o problema eterno do desenvolvimento em equipe.

O **Docker** resolve isso ao isolar cada serviço em um container — um ambiente autocontido com tudo que o serviço precisa para rodar. Com o **Docker Compose**, você define todos os serviços da sua infraestrutura em um único arquivo YAML e sobe tudo com um comando.

> **Pré-requisito:** Docker Desktop instalado. Download em [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/).
>
> **Nota:** Em ambientes corporativos onde o Docker Desktop não está disponível (licença paga ou bloqueio de TI), o [Rancher Desktop](https://rancherdesktop.io/) e o [Podman](https://podman.io/) são alternativas gratuitas e funcionalmente equivalentes para este curso. Ambos suportam `docker-compose.yml` e os comandos `docker compose` usados aqui.
>
> **Nota:** Em ambientes corporativos onde o Docker Desktop não está disponível (licença paga ou bloqueio de TI), o [Rancher Desktop](https://rancherdesktop.io/) e o [Podman](https://podman.io/) são alternativas gratuitas e funcionalmente equivalentes para este curso. Ambos suportam `docker-compose.yml` e os comandos `docker compose` usados aqui.

---

## 2. Conceitos Básicos do Docker

Antes de escrever o `docker-compose.yml`, vale entender brevemente:

- **Image (Imagem):** template somente-leitura que define o conteúdo de um container. Ex.: a imagem `postgres:17` contém tudo para rodar o PostgreSQL 18.
- **Container:** instância em execução de uma imagem. Você pode criar vários containers a partir da mesma imagem.
- **Volume:** mecanismo para persistir dados gerados pelo container fora do seu sistema de arquivos efêmero. Sem volume, os dados do banco são perdidos ao reiniciar o container.
- **Network:** rede virtual que permite a comunicação entre containers. O Docker Compose cria uma rede padrão automaticamente para todos os serviços do mesmo arquivo.
- **Port mapping:** mapeamento de portas (`HOST:CONTAINER`) que expõe portas do container no host. Ex.: `5432:5432` expõe a porta 5432 do container na porta 5432 da sua máquina.

---

## 3. Criando o docker-compose.yml

Na raiz do seu projeto, crie o arquivo `docker-compose.yml`:

```yaml
services:
  postgres:
    image: postgres:17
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

### Entendendo cada seção

**`services:`**  
Define os serviços (containers) que serão criados. Aqui temos `postgres` e `redis`.

**`image:`**  
Qual imagem Docker usar. `postgres:17` busca a imagem oficial do PostgreSQL versão 18 no Docker Hub. `redis:latest` usa a versão mais recente do Redis.

**`container_name:`**  
Nome fixo para o container, em vez de um nome gerado aleatoriamente. Facilita referenciar o container em outros comandos.

**`environment:`**  
Variáveis de ambiente passadas para o container. O PostgreSQL usa `POSTGRES_USER`, `POSTGRES_PASSWORD` e `POSTGRES_DB` para criar o usuário e banco de dados na primeira inicialização.

**`ports:`**  
Mapeamento `HOST:CONTAINER`. A porta 5432 do container (PostgreSQL padrão) é exposta na porta 5432 da sua máquina. Redis usa a porta 6379.

**`volumes:`**  
Monta um volume nomeado no caminho onde o serviço armazena dados. `postgres_data` persiste os dados do banco; `redis_data` persiste os dados do Redis. Os volumes nomeados são gerenciados pelo Docker e sobrevivem a reinicializações.

**`healthcheck:`**  
Configura uma verificação de saúde que o Docker executa periodicamente. O `pg_isready` verifica se o PostgreSQL está pronto para aceitar conexões. O `redis-cli ping` verifica o Redis. Outros serviços podem aguardar o healthcheck usando `depends_on`.

**`volumes:` (nível raiz)**  
Declara os volumes nomeados usados pelos serviços.

---

## 4. Comandos Essenciais do Docker Compose

Todos os comandos devem ser executados no mesmo diretório onde está o `docker-compose.yml`:

### Subir os serviços

```bash
docker compose up -d
```

- `up`: cria e inicia os containers.
- `-d`: modo "detached" (em segundo plano). Sem `-d`, os logs ficam no terminal e Ctrl+C para tudo.

**Primeira execução:** o Docker baixará as imagens do Docker Hub. Pode levar alguns minutos dependendo da conexão.

### Verificar o status dos serviços

```bash
docker compose ps
```

Saída esperada:
```
NAME           IMAGE          COMMAND                  SERVICE    CREATED        STATUS                    PORTS
api_postgres   postgres:17    "docker-entrypoint.s…"   postgres   2 minutes ago  Up 2 minutes (healthy)    0.0.0.0:5432->5432/tcp
api_redis      redis:latest   "docker-entrypoint.s…"   redis      2 minutes ago  Up 2 minutes (healthy)    0.0.0.0:6379->6379/tcp
```

`(healthy)` confirma que os healthchecks passaram.

### Ver logs dos serviços

```bash
docker compose logs             # logs de todos os serviços
docker compose logs postgres    # apenas logs do PostgreSQL
docker compose logs -f redis    # segue os logs do Redis em tempo real (como tail -f)
```

### Parar e remover os containers

```bash
docker compose down             # para e remove containers (preserva volumes)
docker compose down -v          # para, remove containers E volumes (apaga os dados!)
```

> **Cuidado:** `down -v` apaga todos os dados dos bancos de dados. Use apenas quando quiser um ambiente completamente limpo.

### Outros comandos úteis

```bash
docker compose stop             # para os containers sem remover
docker compose start            # reinicia containers parados
docker compose restart          # reinicia containers em execução
docker compose exec postgres psql -U api_user -d api_db  # acessa o psql dentro do container
docker compose exec redis redis-cli                       # acessa o redis-cli dentro do container
```

---

## 5. Verificando a Conectividade

### Conectando ao PostgreSQL

Para verificar que o PostgreSQL está acessível, você pode usar o `psql` via Docker (sem precisar instalar o cliente localmente):

```bash
docker compose exec postgres psql -U api_user -d api_db
```

Ou conecte via Python com `psycopg2`:

```bash
uv add psycopg2-binary
```

```python
import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="api_db",
    user="api_user",
    password="api_password",
)
print("Conexão com PostgreSQL bem-sucedida!")
conn.close()
```

### Conectando ao Redis

```bash
uv add redis
```

```python
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)
r.set("teste", "funcionando!")
print(r.get("teste"))  # "funcionando!"
```

---

## 6. String de Conexão para SQLModel / SQLAlchemy

Quando formos usar o SQLModel (M05), precisaremos da string de conexão ao PostgreSQL. Com a configuração do `docker-compose.yml` acima, ela fica:

```
postgresql://api_user:api_password@localhost:5432/api_db
```

Para produção, **nunca coloque credenciais diretamente no código**. Use variáveis de ambiente (via `.env` + `python-dotenv` ou `pydantic-settings`). Veremos isso na prática no M05.

---

## 7. Boas Práticas

- **Nunca comite o `docker-compose.yml` com senhas reais** em projetos públicos. Use variáveis de ambiente ou um arquivo `.env` (e adicione `.env` ao `.gitignore`).
- **Sempre declare volumes** para serviços que persistem dados — senão você perde os dados ao reiniciar.
- **Use healthchecks** para garantir que os serviços estão prontos antes de a aplicação tentar se conectar.
- **Use `docker compose down` (sem `-v`) no dia a dia** para preservar os dados entre sessões de trabalho.

---

## Resumo do Módulo

- Docker isola serviços em containers, eliminando conflitos de versão e o problema "funciona na minha máquina".
- O `docker-compose.yml` define toda a infraestrutura local em um único arquivo declarativo.
- `docker compose up -d` sobe todos os serviços em segundo plano; `docker compose down` os para.
- `docker compose ps` e `docker compose logs` ajudam a monitorar o estado dos containers.
- Volumes nomeados garantem que os dados do banco sobrevivem a reinicializações de containers.
- A string de conexão ao PostgreSQL com a configuração do módulo é `postgresql://api_user:api_password@localhost:5432/api_db`.
