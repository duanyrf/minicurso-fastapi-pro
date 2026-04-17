# M04 — Rubricas de Avaliação: Infraestrutura Local com Docker Compose

**Módulo:** M04 — Infraestrutura Local com Docker Compose  
**Objetivos avaliados:** M04-LO01, M04-LO02, M04-LO03

---

## Rubrica 1 — Exercício 1: Criando o docker-compose.yml (M04-LO01)

**Tipo:** Prático com perguntas conceituais  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Arquivo `docker-compose.yml` criado com os dois serviços (postgres, redis) | 3 |
| Serviços sobem sem erros (`docker compose up -d`) | 3 |
| Pergunta a — descreve o download das imagens na primeira execução | 3 |
| Pergunta b — confirma status `(healthy)` após aguardar | 3 |
| Pergunta c — explica volumes nomeados vs bind mounts corretamente | 3 |

**Critério para pergunta c (completo):**
- Volumes são gerenciados pelo Docker e independentes do caminho do projeto: 2 pontos.
- Melhor para banco de dados por portabilidade e sem problemas de permissão: 1 ponto adicional.

---

## Rubrica 2 — Exercício 2: Gerenciando o Ciclo de Vida (M04-LO02)

**Tipo:** Prático observacional  
**Pontuação máxima:** 20 pontos (4 pontos por item a–e)

| Item | Critério de avaliação completo |
|---|---|
| a | Identifica a linha `database system is ready to accept connections` nos logs |
| b | Percebe que `Ctrl+C` para apenas o comando `logs`, não o serviço Redis |
| c | Relata status `Exited` após `docker compose stop` |
| d | Confirma que dados persistem após `docker compose start` |
| e | Explica corretamente que `down` remove containers mas preserva volumes |

**Ponto de atenção:** Alunos que confundem `docker compose stop` com `docker compose down` ou que acham que `down` apaga os dados devem ser corrigidos — é um mal-entendido comum.

---

## Rubrica 3 — Exercício 3: Verificando Conectividade com PostgreSQL (M04-LO03)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Acessa o psql via `docker compose exec` e executa `SELECT version()` | 4 |
| Script Python criado e executa sem erros (`Conexao com PostgreSQL bem-sucedida!`) | 4 |
| Pergunta a — descreve o `OperationalError` por porta incorreta | 3 |
| Pergunta b — descreve o `OperationalError` por containers parados | 4 |

---

## Rubrica 4 — Exercício 4: Verificando Conectividade com Redis (M04-LO03)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| Script Python criado e executa corretamente | 4 |
| Pergunta a — explica TTL e sua importância em cache | 5 |
| Pergunta b — explica que o Redis apaga a chave ao expirar | 3 |
| Pergunta c — observa que o valor retorna `None` após o TTL | 3 |

**Critério para pergunta a (completo):**
- Define TTL como tempo de vida da chave: 2 pontos.
- Conecta ao contexto de cache (evitar dados desatualizados): 3 pontos adicionais.

---

## Pontuação Total do Módulo M04

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 15 |
| Exercício 2 | 20 |
| Exercício 3 | 15 |
| Exercício 4 | 15 |
| **Total** | **65** |

**Escala de conceitos:**
- 58–65 pontos (89–100%): Excelente
- 45–57 pontos (70–88%): Satisfatório
- 32–44 pontos (50–69%): Precisa melhorar
- Abaixo de 32 (< 50%): Insuficiente

**Observação:** O Exercício 5 (variáveis de ambiente) é opcional. Alunos que o completam demonstram consciência de boas práticas de segurança — merecem menção especial.
