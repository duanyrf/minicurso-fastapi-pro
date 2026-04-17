# Pipeline de Producao de Materiais Pedagogicos

Sistema automatizado de producao de materiais didaticos para cursos, utilizando agentes especialistas do Claude Code organizados em um pipeline sequencial com revisoes de qualidade.

## Pre-requisitos

- [Claude Code](https://claude.ai/code) instalado e configurado
- Arquivo `course-profile.md` na raiz do projeto com as informacoes do curso

## Quick Start

1. Edite o arquivo `course-profile.md` com os dados do seu curso (veja o formato abaixo).
2. Execute o orquestrador no Claude Code:

```
claude "Invoque o agente orchestrator para produzir todos os materiais do curso."
```

3. Acompanhe o progresso em `pipeline/orchestration-log.md`.
4. Encontre os materiais produzidos em `pipeline/`.

## Formato do `course-profile.md`

```markdown
# Course Profile

## Course Title
[Nome do curso]

## Total Estimated Hours
[Carga horaria estimada]

## Target Audience
[Descricao do publico-alvo]

## Age Range
[Faixa etaria]

## Prior Knowledge Level
[Iniciante / Intermediario / Avancado — com descricao do que os alunos ja sabem]

## Tone
[Formal / Conversacional / Tecnico]

## Language
[Idioma dos materiais]

## Course Objective (optional)
[Objetivo principal que o curso pretende alcançar]

## Technology Stack (optional)
- [Ferramenta/plataforma 1]
- [Ferramenta/plataforma 2]

## Content Notes (optional)
- [Observação 1 sobre o conteúdo programático]
- [Observação 2]

## Requested Modules (optional)
- [Modulo 1]
- [Modulo 2]
- [...]
```

## Agentes Especialistas

| Agente | Modelo | Papel | Entrada | Saida |
|--------|--------|-------|---------|-------|
| **orchestrator** | Sonnet | Coordena todo o pipeline, delegando tarefas aos sub-agentes na ordem correta e gerenciando ciclos de revisao | `course-profile.md` | `pipeline/orchestration-log.md` |
| **curriculum-designer** | Sonnet | Define a estrutura macro do curso: modulos, objetivos de aprendizagem (Bloom), sequencia didatica e carga horaria | `course-profile.md` | `pipeline/01-curriculum.json` |
| **content-writer** | Sonnet | Produz o conteudo textual de cada modulo: explicacoes, exemplos, analogias e narrativa didatica | `01-curriculum.json`, `course-profile.md` | `pipeline/02-content/[MODULE_ID]-content.md` |
| **exercise-generator** | Sonnet | Cria exercicios alinhados aos objetivos: multipla escolha, questoes abertas, estudos de caso e atividades praticas | `01-curriculum.json`, `[MODULE_ID]-content.md` | `pipeline/03-exercises/[MODULE_ID]-exercises.md` |
| **rubric-builder** | Sonnet | Cria rubricas de avaliacao, gabaritos comentados e criterios de correcao para os exercicios | `[MODULE_ID]-exercises.md`, `[MODULE_ID]-content.md`, `01-curriculum.json` | `pipeline/04-rubrics/[MODULE_ID]-rubrics.md` |
| **slide-scripter** | Sonnet | Transforma o conteudo escrito em roteiros slide-a-slide com notas do apresentador e direcoes visuais | `[MODULE_ID]-content.md`, `[MODULE_ID]-exercises.md`, `01-curriculum.json` | `pipeline/05-slides/[MODULE_ID]-slides.md` |
| **reviewer-pedagogical** | Opus | Audita todos os materiais produzidos contra os objetivos de aprendizagem, verificando lacunas, desalinhamentos e problemas de progressao | Todos os arquivos do pipeline | `pipeline/06-reviews/pedagogical-review.json` |
| **accessibility-checker** | Haiku | Revisa os materiais quanto a legibilidade, linguagem inclusiva e adequacao para entrega em LMS | Todos os arquivos do pipeline | `pipeline/06-reviews/accessibility-review.json` |

## Fluxo do Pipeline

O pipeline e executado em 6 fases sequenciais pelo agente **orchestrator**:

```
Phase 1                Phase 2                    Phase 3              Phase 4          Phase 5          Phase 6
Curriculum             Content + Exercises        Complementary        Pedagogical      Accessibility    Final
Structure              (per module)               Materials            Review           Review           Report
                                                  (per module)

+-----------------+    +-------------------+      +---------------+    +-----------+    +-----------+    +--------+
| curriculum-     |--->| content-writer    |----->| rubric-       |--->| reviewer- |--->| access.   |--->| Log &  |
| designer        |    | (M01, M02, ...)   |      | builder       |    | pedagog.  |    | checker   |    | Report |
|                 |    +-------------------+      | (per module)  |    |           |    |           |    |        |
| 01-curriculum   |    | exercise-         |      +---------------+    | pedagog.  |    | access.   |    | orches.|
| .json           |    | generator         |      | slide-        |    | review    |    | review    |    | log.md |
+-----------------+    | (per module)      |      | scripter      |    | .json     |    | .json     |    +--------+
                       +-------------------+      | (per module)  |    +-----------+    +-----------+
                                                  +---------------+
```

### Fase 1 — Estrutura Curricular
O `curriculum-designer` le o `course-profile.md` e gera `pipeline/01-curriculum.json` com a estrutura completa do curso: modulos, objetivos de aprendizagem categorizados pela taxonomia de Bloom, pre-requisitos entre modulos e carga horaria estimada.

### Fase 2 — Conteudo e Exercicios (por modulo)
Para cada modulo definido no curriculo:
1. O `content-writer` produz o conteudo textual do modulo.
2. Somente apos o conteudo estar pronto, o `exercise-generator` cria os exercicios alinhados ao que foi ensinado.

Modulos sem dependencias entre si podem ser processados em paralelo.

### Fase 3 — Materiais Complementares (por modulo)
Apos conteudo e exercicios estarem prontos para um modulo:
- O `rubric-builder` cria rubricas e gabaritos para os exercicios.
- O `slide-scripter` transforma o conteudo em roteiro de slides.

Estes dois agentes podem rodar em paralelo para o mesmo modulo.

### Fase 4 — Revisao Pedagogica
O `reviewer-pedagogical` (modelo Opus) audita todos os materiais produzidos, verificando:
- Alinhamento conteudo-objetivos
- Completude e progressao
- Validade dos exercicios
- Consistencia das rubricas
- Fidelidade dos slides

Se encontrar problemas criticos, o orchestrator re-invoca o agente responsavel para corrigir. Maximo de 3 ciclos de revisao.

### Fase 5 — Revisao de Acessibilidade
O `accessibility-checker` audita todos os materiais quanto a:
- Legibilidade (tamanho de sentencas, jargao indefinido)
- Linguagem inclusiva
- Conformidade para entrega em LMS (alt-text, acronimos, uso de cor)

Se encontrar bloqueadores, o orchestrator re-invoca o agente responsavel. Maximo de 2 ciclos de revisao.

### Fase 6 — Relatorio Final
O orchestrator gera o `pipeline/orchestration-log.md` com o resumo de todos os arquivos produzidos, carga horaria total, e quaisquer alertas nao resolvidos das revisoes.

## Estrutura de Diretorios

```
/
├── course-profile.md              # Perfil do curso (input do usuario)
├── README.md                      # Este arquivo
├── .claude/
│   └── agents/
│       ├── orchestrator.md        # Coordenador do pipeline
│       ├── curriculum-designer.md # Arquiteto curricular
│       ├── content-writer.md      # Autor de conteudo
│       ├── exercise-generator.md  # Gerador de exercicios
│       ├── rubric-builder.md      # Especialista em rubricas
│       ├── slide-scripter.md      # Roteirista de slides
│       ├── reviewer-pedagogical.md # Revisor pedagogico
│       └── accessibility-checker.md # Revisor de acessibilidade
│
└── pipeline/                      # Saidas produzidas pelo pipeline
    ├── 01-curriculum.json         # Estrutura curricular
    ├── 02-content/                # Conteudo textual por modulo
    │   ├── M01-content.md
    │   └── M02-content.md
    ├── 03-exercises/              # Exercicios por modulo
    │   ├── M01-exercises.md
    │   └── M02-exercises.md
    ├── 04-rubrics/                # Rubricas por modulo
    │   └── M01-rubrics.md
    ├── 05-slides/                 # Roteiros de slides por modulo
    │   └── M01-slides.md
    ├── 06-reviews/                # Resultados das revisoes
    │   ├── pedagogical-review.json
    │   └── accessibility-review.json
    └── orchestration-log.md       # Log de execucao do pipeline
```

## Ciclos de Revisao

O pipeline inclui mecanismos de controle de qualidade com limites de iteracao:

- **Revisao pedagogica:** ate 3 ciclos. Problemas `critical` bloqueiam a aprovacao e disparam re-invocacoes dos agentes responsaveis. Alertas `warning` e `suggestion` sao reportados mas nao bloqueiam.
- **Revisao de acessibilidade:** ate 2 ciclos. Problemas `blocker` bloqueiam a aprovacao. Alertas `recommended` e `optional` sao reportados mas nao bloqueiam.

Se os limites de ciclos forem atingidos sem resolver todos os problemas criticos, o pipeline para e reporta os problemas restantes ao usuario.
