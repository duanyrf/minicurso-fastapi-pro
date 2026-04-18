# M01 — Exercícios: Fundamentos de APIs Web Backend e REST

**Módulo:** M01 — Fundamentos de APIs Web Backend e REST  
**Objetivos cobertos:** M01-LO01, M01-LO02, M01-LO03

---

## Exercício 1 — Identificação de Métodos HTTP (M01-LO01)

**Tipo:** Múltipla escolha  
**Dificuldade:** Básica

Para cada situação abaixo, escolha o método HTTP mais adequado:

**a)** Um aplicativo de e-commerce precisa exibir os detalhes de um produto específico.
- A) POST  
- B) GET  
- C) DELETE  
- D) PUT  

**b)** Um usuário deseja atualizar **somente o número de telefone** do seu perfil, sem alterar os outros campos.
- A) GET  
- B) PUT  
- C) PATCH  
- D) DELETE  

**c)** Um sistema de gerenciamento de tarefas precisa adicionar uma nova tarefa à lista.
- A) GET  
- B) DELETE  
- C) POST  
- D) PATCH  

**d)** O administrador precisa remover permanentemente um registro de produto descontinuado.
- A) GET  
- B) POST  
- C) PATCH  
- D) DELETE  

**e)** Um sistema de estoque precisa substituir completamente (todos os campos) os dados de um fornecedor.
- A) PUT  
- B) PATCH  
- C) GET  
- D) POST  

> **Gabarito:** Consulte `pipeline/04-rubrics/M01-rubrics.md`.

> **Gabarito:** Consulte `pipeline/04-rubrics/M01-rubrics.md`.

---

## Exercício 2 — Interpretação de Códigos de Status (M01-LO02)

**Tipo:** Associação  
**Dificuldade:** Básica

Associe cada situação ao código de status HTTP correto:

| Situação | Código |
|---|---|
| 1. O recurso solicitado não foi encontrado no banco de dados. | ( ) 200 |
| 2. Um novo usuário foi cadastrado com sucesso. | ( ) 201 |
| 3. A requisição foi bem-sucedida e retornou os dados solicitados. | ( ) 204 |
| 4. O token de autenticação está expirado. | ( ) 400 |
| 5. Os dados enviados estão em formato inválido (JSON malformado). | ( ) 401 |
| 6. O usuário está autenticado mas não tem permissão para acessar o recurso. | ( ) 403 |
| 7. Um item foi deletado com sucesso e não há conteúdo para retornar. | ( ) 404 |
| 8. Houve um erro inesperado no servidor ao processar a requisição. | ( ) 409 |
| 9. O e-mail informado já está cadastrado no sistema. | ( ) 500 |

**Gabarito:** 1→404, 2→201, 3→200, 4→401, 5→400, 6→403, 7→204, 8→500, 9→409

---

## Exercício 3 — Design de URLs RESTful (M01-LO01, M01-LO03)

**Tipo:** Análise e correção  
**Dificuldade:** Intermediária

As URLs e métodos abaixo violam as convenções REST. Para cada um, identifique o problema e reescreva de forma correta.

**a)** `POST /criarCliente`  
**Problema:** verbo na URL — a ação deve ser expressa pelo método HTTP, não pela URL.  
**Correção:** `POST /clientes`

**b)** `GET /deletarPedido/15`  
**Problema:** uso do método GET para uma operação destrutiva; verbo na URL.  
**Correção:** `DELETE /pedidos/15`

**c)** `POST /produtos/buscar`  
**Problema:** operação de leitura (busca) não deve usar POST nem ter verbo na URL.  
**Correção:** `GET /produtos?q=termo_de_busca`

**d)** `PUT /atualizarSenha/usuario/7`  
**Problema:** verbo na URL; para uma atualização parcial de campo específico, PATCH é mais semântico.  
**Correção:** `PATCH /usuarios/7` (com o campo `senha` no corpo da requisição)

**e)** `DELETE /remover?tipo=produto&id=99`  
**Problema:** verbo na URL; parâmetros de identificação de recurso devem estar no path.  
**Correção:** `DELETE /produtos/99`

---

## Exercício 4 — Análise de Cenário REST (M01-LO03)

**Tipo:** Dissertativo curto  
**Dificuldade:** Intermediária

Leia o cenário abaixo e responda às perguntas:

> Uma empresa está desenvolvendo uma API para um sistema de biblioteca. A equipe está debatendo se deve armazenar o `usuarioId` do cliente na sessão do servidor para que ele não precise enviá-lo em cada requisição de empréstimo de livro.

**a)** Essa abordagem é compatível com o princípio de statelessness do REST? Justifique.

**Resposta esperada:** Não. O princípio de statelessness determina que cada requisição deve conter todas as informações necessárias para ser processada, sem que o servidor precise de contexto armazenado de requisições anteriores. Armazenar o `usuarioId` na sessão do servidor viola esse princípio. A solução correta é enviar o `usuarioId` em cada requisição — seja como parte da URL (`/usuarios/42/emprestimos`), seja via token de autenticação (ex.: JWT no header `Authorization`).

**b)** Quais são as vantagens práticas de seguir o princípio de statelessness em um sistema de alta demanda?

**Resposta esperada:** A principal vantagem é a facilidade de escalar horizontalmente. Se o servidor não guarda estado de sessão, qualquer instância do cluster pode atender qualquer requisição, sem necessidade de "sticky sessions" ou memória de sessão compartilhada. Isso simplifica a infraestrutura e aumenta a resiliência do sistema.

---

## Exercício 5 — Caso Prático: Definindo a API de um Blog (M01-LO01, M01-LO02, M01-LO03)

**Tipo:** Projeto curto / discussão em grupo  
**Dificuldade:** Intermediária a Avançada

Você foi designado para projetar a API REST de um blog simples com as seguintes funcionalidades: listar posts, ler um post específico, criar post, editar post, publicar/despublicar post (mudança de status) e deletar post. Posts têm comentários que também precisam de operações CRUD.

**Tarefa:** Monte uma tabela com pelo menos 10 endpoints, definindo: método HTTP, URL, código de status de sucesso esperado e breve descrição.

**Exemplo de resposta esperada (parcial):**

| Método | URL | Status de sucesso | Descrição |
|--------|-----|-------------------|-----------|
| GET | /posts | 200 | Lista todos os posts publicados |
| GET | /posts/{id} | 200 | Retorna um post específico |
| POST | /posts | 201 | Cria um novo post (rascunho) |
| PUT | /posts/{id} | 200 | Atualiza todos os dados de um post |
| PATCH | /posts/{id}/status | 200 | Publica ou despublica um post |
| DELETE | /posts/{id} | 204 | Remove um post |
| GET | /posts/{id}/comentarios | 200 | Lista comentários de um post |
| POST | /posts/{id}/comentarios | 201 | Adiciona um comentário |
| PUT | /posts/{id}/comentarios/{cid} | 200 | Edita um comentário |
| DELETE | /posts/{id}/comentarios/{cid} | 204 | Remove um comentário |

*Critério de avaliação: consistência entre método, URL e código de status; ausência de verbos nas URLs; uso correto da hierarquia de recursos.*
