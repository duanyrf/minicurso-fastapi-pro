# Course Profile

## Course Title
Desenvolvimento de Web APIs REST - Indo além do Básico

## Total Estimated Hours
4 horas

## Target Audience
Alunos do curso de Engenharia de Software, da Faculdade iCEV. 

## Age Range
21–25 anos

## Prior Knowledge Level
Iniciantes em geral. Eles já possuem conhecimento básico sobre a linguagem Python e sobre desenvolvimento de API Web Backend. Um pequeno grupo de alunos já atua no mercado como desenvolvedores, portanto possuem conhecimento intermediário/avançado sobre esse tema.

## Tone
Conversacional

## Language
Português (Brasil)

## Course Objective (optional)
Capacitar os alunos a desenvolver APIs Web Backend segundo o modelo REST, bem como de ensinar sobre outras ferramentas técnicas importantes para o ecossistema do desenvolvedor Python. O conteúdo ministrado no curso pretende ir além de tópicos básicos, incluindo assuntos mais avançados e importantes para a atuação de um engenheiro de software pleno.

## Technology Stack (optional)
A stack de tecnologia inclui, mas não se limita a:

- Linguagem de programação Python versão 3.12 ou superior;
- Gerenciador de pacotes e projetos Python UV (disponível neste [site](https://docs.astral.sh/uv/));
- Framework FastAPI (disponível neste [site](https://fastapi.tiangolo.com/)) na sua  versão mais atual;
- Biblioteca SQLModel (disponível neste [site](https://sqlmodel.tiangolo.com/)) como ORM, na sua versão mais atual;
- Banco de Dados PostgreSQL versão 18;
- Banco de Dados em Memória Redis, em sua última versão.

## Requested Modules (optional)
O conteúdo a ser ensinado deve incluir:

- Revisão rápida sobre conceitos fundamentais de API Web Backend, como métodos HTTP, códigos de status HTTP, padrão REST. Duração estimada de 15 minutos.
- Instruções sobre como instalar e usar a ferramenta UV. Duração estimada de 5 minutos.
- Instruções sobre como criar e executar um projeto de uma API básica com FastAPI, contendo apenas um arquivo principal com dois endpoints de exemplo. Duração estimada de 10 minutos.
- Validação de tipos de dados de entrada usando o pacote Pydantic (vide exemplos neste [site](https://www.compilenrun.com/docs/framework/fastapi/fastapi-pydantic/fastapi-model-validation)). Duração estimada de 15 minutos.
- Definição do código de status da resposta, e possibilidade de retornar um código de status diferente do padrão definido (usando o pacote Response do FastAPI). Duração estimada de 15 minutos.
- Uso de container Docker para levantar serviços (Bancos de dados Postgres e Redis) com docker compose. Duração estimada de 20 minutos.
- Persistência de informações em Banco de Dados usando SQLModel. Duração estimada de 30 minutos.
- Paginação de resultados de consulta, usando as abordagens: Definição manual de OFFSET e LIMIT através do statement `select` do SQLModel; e usando a biblioteca `fastapi-pagination` com os tipos de paginação *Page* e por *Cursor-Based* (referência disponível neste [site](https://share.google/aimode/xE5zh4qgdj09NOslE)). Duração estimada de 50 minutos.
- Cache de dados usando Redis (referência disponível nestes sites: [Artigo do Medium](https://medium.com/@suganthi2496/building-a-rest-api-with-fastapi-and-redis-caching-278c4dc07d70) e [Consulta ao Gemini](https://share.google/aimode/hReqyFE9najP88JWC)). Duração estimada de 50 minutos.
- **CONTEÚDO EXTRA**: caso ainda haja tempo disponível, ensinar sobre como utilizar a Scalar UI ao invés de Swagger (referência disponível nestes sites: [Documentação Oficial do Scalar UI](https://scalar.com/products/api-references/integrations/fastapi) e [Artigo do Dev.to](https://dev.to/aldorax/supercharging-your-fastapi-documentation-with-scalar-3g5o)). Duração estimada de 20 minutos.
