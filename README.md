# skills

Uma coleção de [Agent Skills](https://docs.claude.com/en/docs/claude-code/skills) para ferramentas de agente (ex: Claude Code, Codex), construída em torno de um workflow de entrega de software orientado a domínio: transformar um problema em um épico, um épico em issues verticais, uma issue em código testado e revisado, e código em um PR mergeável.

Marketplace `skills` com um plugin, `fst`. Os comandos levam o nome do plugin como prefixo, ex.: `/fst:tdd`; o autocomplete já reconhece a skill ao digitar apenas o nome dela.

## Skills

| Comando            | Para quê                                                                                                                                                | Classificação |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| `/fst:grill-me`    | Confronta plano de discovery/delivery com o domínio até fechar um consenso; atualiza glossário com terminologia do domínio e ADRs com decisões técnicas | HITL          |
| `/fst:prototype`   | Gera um Protótipo de código descartável para responder a uma pergunta de design (de lógica complexa em código ou de UI)                                 | HITL          |
| `/fst:to-epic`     | Sintetiza o contexto da conversa em um épico e o publica no GitHub, sem entrevistar o usuário                                                           | AFK           |
| `/fst:to-issues`   | Deriva o épico em issues GitHub por fatias verticais (_tracer bullets_), ligadas como filhas dele                                                       | HITL          |
| `/fst:wayfinder`   | Conduz um épico maior que 1 sessão: resolve as decisões uma a uma e deriva as entregas (para 1 sessão, use grill-me)                                    | HITL / AFK    |
| `/fst:tdd`         | Implementa uma issue com TDD (Red-green-refactor), com grilling inicial para aprovação do plano                                                         | HITL / AFK    |
| `/fst:review-code` | Revisa o código do diff como arquiteto sênior, referenciando CAs da issue e as diretrizes do projeto; aceita o escopo `prod` ou `test`                  | AFK           |
| `/fst:verify`      | Fecha uma implementação: revisão por dois subagentes em paralelo (produção e testes), triagem com refatoração e teste de mutação manual                 | AFK           |
| `/fst:standards`   | Lê as diretrizes por slug: a base do plugin mais o complemento do projeto consumidor (que prevalece)                                                    | AFK           |
| `/fst:pr`          | Gera um corpo de PR seguindo o template do projeto: resumo visual, evidência antes/depois, plano de QA ponta-a-ponta e criticidade do merge             | AFK           |
| `/fst:retro`       | Retrospectiva de sessões (por id, ou a anterior): resume o log e propõe checks, diretrizes e ajustes de AGENTS.md; a mudança na base vai por issue      | HITL          |

### Legenda de classificação

- **HITL (Human In The Loop)**: a skill não consegue terminar sem um ponto de decisão humana (responder perguntas, aprovar um plano ou rascunho, fechar um consenso).
- **AFK (Away From Keyboard)**: a skill roda de ponta a ponta com o contexto que recebe e produz um artefato finalizado sem esperar pelo usuário.
- **HITL / AFK**: um híbrido — parte da skill roda autonomamente (ex: um tracer bullet, um ciclo RED/GREEN) enquanto outra parte exige um checkpoint humano explícito (ex: edge cases, o plano de teste).

> **Essas skills são iniciadas pelo usuário, exceto `standards`, que o agente também invoca (é referência compartilhada, ver [Slugs de diretrizes](#slugs-de-diretrizes)).** Descrições como "use quando o usuário quiser..." descrevem *quando um humano deve invocar a skill* (ex: via `/tdd`, `/grill-me`) — nenhuma delas deve disparar autonomamente no meio de uma conversa sem ser explicitamente solicitada. Dito isso, o LLM pode sugerir proativamente uma dessas skills, e você pode continuar a sessão invocando-a.

## Outras skills

Fora do workflow abaixo.

| Comando                   | Para quê                                                                                                | Classificação |
|---------------------------|---------------------------------------------------------------------------------------------------------|---------------|
| `/fst:handoff`            | Compacta a conversa em documento de handoff para outro agente continuar (evita alucinações)             | AFK           |
| `/fst:teach`              | Ensina o usuário sobre um tópico dentro do projeto, ao longo de múltiplas sessões e lições persistentes | HITL          |
| `/fst:writing-for-agents` | Escreve skills, `AGENTS.md` e outros docs consumidos por agentes                                        | AFK           |

## Workflow interdisciplinar

Essas skills foram desenhadas para serem encadeadas ao longo da vida de uma funcionalidade, de uma ideia de tamanho indefinido a um PR mergeado:

```mermaid
flowchart LR
    A[Ideia] --> Z{Cabe em uma sessão?}
    Z -- sim --> B["/grill-me (discovery)"]
    Z -- não --> W["/wayfinder"]
    B --> C["/to-epic"]
    C --> D["/to-issues"]
    B -- "atividades de uma história/tarefa" --> D
    W -- "issues de Delivery" --> G
    D --> G["/tdd"]
    G --> V["/verify"]
    V --> J["/pr"]
    J --> R["/retro"]
    R --> K[Merge]

    B -.- P["/prototype"]
    W -.- P
```

1. **Discovery e alinhamento com o agente**: o objetivo é alcançar um **entendimento compartilhado** com o agente. Participe de forma **proativa**: questione, corrija e traga contexto, em vez de só reagir concordando com tudo o que ele recomenda. Desafie o framing do problema e os limites do MVP. Quando research, grilling e prototyping cabem todos em uma sessão (ou em uma cadeia curta delas), conduza com `grill-me`, recorrendo a `prototype` sempre que uma questão de design precisar de um artefato concreto para reagir — cada sessão retoma a anterior através de um `HANDOFF.md` gerado por `/handoff`. Quando o esforço é grande demais para isso — mais decisões em aberto do que uma sessão ou uma cadeia curta de handoffs comporta — conduza com `wayfinder` em vez disso: ele publica o épico logo no início, resolve as decisões em aberto uma por sessão, como issues de **Discovery**, e deriva as issues de **Delivery** conforme o escopo fica claro. Em todos os casos, atualize o glossário do projeto com nova terminologia de domínio conforme as decisões se fecham. No caminho do `grill-me`, sintetize depois o escopo acordado em um épico com `to-epic`.
2. **Decomposição**: quebre o épico em issues independentes, fatiadas verticalmente com `to-issues`. No caminho do `wayfinder`, ele mesmo invoca `to-issues` a cada parte decidida. Se uma história ou tarefa já criada for complexa demais, passe-a por `grill-me` e depois direto por `to-issues`, sem `to-epic`, para dividi-la em atividades.
3. **Implementação**: construa o comportamento test-first com `tdd`. Ele abre com um grilling de entrega (`grill-me`, modo delivery) que estressa o plano técnico contra os ADRs e as convenções de nomenclatura, projeta a interface e segue com red-green.
4. **Verificação, refatoração e entrega**: a passada em nível sênior vem do `review-code`, que o `verify` despacha em dois subagentes (produção e testes), e é seguida de refatoração e testes de mutação; fora do TDD, invoque `verify` ao concluir a alteração. Depois gere o PR com `pr`.
5. **Retrospectiva**: numa sessão nova, `retro` resume o log da sessão anterior (ou das indicadas) e propõe checks, diretrizes e ajustes de `AGENTS.md` que evitariam os erros e as devoluções ao dev. A mudança na base do plugin vai por issue, aprovada pelo dev antes de publicar.

Considerações:

- **Continuidade**: sempre que uma sessão precisar terminar antes de a issue estar concluída (pressão de janela de contexto perto do limiar de 40% da capacidade, fim do dia, passando o trabalho para outra pessoa), `handoff` compacta a conversa em um doc dedicado para que a próxima sessão (ou agente) possa retomar exatamente naquele ponto sem precisar reconstruir do zero o contexto.
- `wayfinder` substitui a sequência `grill-me` → `to-epic` → `to-issues` apenas quando o trabalho ultrapassa uma única sessão (ou uma cadeia curta de `handoff`). Os dois caminhos produzem a mesma estrutura no GitHub, um épico com issues filhas, e se encontram no `tdd`. Abaixo desse limiar, `grill-me` e `prototype` iteram diretamente entre sessões, cada uma retomando a anterior via um `HANDOFF.md`.
- `handoff` não está atrelado a nenhuma etapa específica. Pode ser chamado de onde quer que a sessão termine: no meio de um `grill-me` enquanto o discovery ainda está sendo moldado, entre issues depois de `to-issues`, no meio de um `tdd` entre ciclos red/green, ou em qualquer outro ponto. É uma "válvula de escape" transversal para todo o workflow, não só uma etapa dele.
- `teach` também fica fora desse ciclo — não é uma etapa do workflow de entrega de software, e sim uma skill autônoma de aprendizado, usada em um workspace de ensino dedicado para adquirir uma habilidade ou conceito técnico qualquer ao longo de múltiplas sessões.
- `writing-for-agents` fica fora desse ciclo — é a referência consultada sempre que o time escreve ou edita uma skill, ou mexe em `AGENTS.md`, para estender esta própria caixa de ferramentas.

### Revisão humana no GitHub

A `review-code` só comenta: `verify` não aprova nem trava o merge. A ação final no GitHub é do revisor humano, conforme os comentários:

| Ação GitHub         | Quando usar                                                                                                        |
|---------------------|--------------------------------------------------------------------------------------------------------------------|
| **Request changes** | Existe ao menos 1 `[must fix]`                                                                                     |
| **Comment**         | Apenas `[should fix]`/`[nitpick]` sem consenso fechado, **ou** ao menos 1 `[question]` pendente                    |
| **Approve**         | Todos os `[must fix]` e `[question]` resolvidos; `[should fix]` e `[nitpick]` com consenso fechado com o Tech Lead |

Após correção, a revisão e as verificações de CI devem ser executadas novamente.

---

## Instalação (por projeto)

1. **Registrar o marketplace**:

```bash
claude plugin marketplace add Franco904/skills --scope project
```

Commite o `.claude/settings.json` gerado. Ele registra o marketplace para quem confiar na pasta, mas **não instala o plugin**.

2. **Instalar o plugin**, depois de confiar na pasta do projeto:

```bash
claude plugin install fst@skills --scope project
```

Sem isso, a aba **Errors** do `/plugin` mostra `Plugin "fst" is enabled in project settings but isn't installed here`.

O auto-update vem desligado por padrão. Ative em `/plugin` > Marketplaces > `skills`, ou declare `"autoUpdate": true` na entrada do marketplace no `.claude/settings.json`.
Sem auto-update, use `/plugin marketplace update skills`.

Referências (documentação oficial do Claude Code):

- [Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference): campos do `marketplace.json`, tipos de `source` e mensagens de validação
- [Plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference): campos do `plugin.json`, regras de caminho e layout de diretórios
- [Plugin loading](https://code.claude.com/docs/en/plugins/loading): como o Claude Code carrega, versiona e atualiza plugins
- [Troubleshooting](https://code.claude.com/docs/en/plugins/troubleshooting): erros comuns de instalação e atualização

## Contrato com o projeto consumidor

As skills assumem que o projeto consumidor tem os seguintes artefatos para harness:

- `GLOSSARY.md`: Glossário da linguagem ubíqua do projeto.
- `docs/adr/`: Architecture Decision Records para decisões difíceis de reverter, surpreendentes sem contexto e não óbvias; nomeadas `NNNN-<slug>.md`. O diretório passa a existir a partir do 1º ADR adicionado.
- `docs/standards/`: complemento do projeto às diretrizes da base, com o que é da linguagem ou do projeto, nomeado `<slug>.md` e opcional para o slug que a base já cobre. A diretriz sem base é só do projeto.
- `.github/pull_request_template.md` (opcional): template usado por `pr`; sem ele, a skill usa o template genérico empacotado no plugin.

### Issues no GitHub

`to-epic`, `to-issues` e `wayfinder` publicam no GitHub com o `gh` autenticado. A hierarquia (Épico, História, Tarefa, Atividade) usa o campo Type da issue, ou labels de mesmo nome quando o repositório não tem esses tipos. As decisões a tomar levam o label `Discovery`. Detalhes em [GITHUB.md](plugins/fst/skills/to-issues/GITHUB.md).

### Slugs de diretrizes

A diretriz é identificada pelo **slug**, nunca pelo número. A skill `standards` lê, para cada slug, a **base** do plugin (`plugins/fst/skills/standards/<slug>.md`, agnóstica de linguagem) e depois o **complemento do projeto consumidor** (o arquivo de `docs/standards/` cujo nome é `<slug>.md`); o projeto consumidor prevalece em caso de conflito, e o slug sem arquivo é ignorado em silêncio.

| Slug               | Usado por                     | Observação                                               |
|--------------------|-------------------------------|----------------------------------------------------------|
| `tests`            | `tdd`, `review-code`          | Toda diretriz `*-tests` (ex.: `all-tests`, `unit-tests`) |
| `interface-design` | `tdd`                         | Design de interfaces de módulos públicos                 |
| `error-handling`   | `review-code`                 | Tratamento de erros                                      |
| `comments`         | `tdd`                         | Comentários                                              |
| `naming`           | `tdd` (sempre), `review-code` | Nomenclatura                                             |

Regras:
- Toda diretriz de teste (`*-tests`) declara em `## Escopo` os arquivos a que se aplica; assim `standards` só a aplica se a tarefa tocar esse Escopo.
- A diretriz `comments` deve ter a seção "Comentário primeiro"; `tdd` a usa para projetar as interfaces públicas.
- O `review-code` lê toda diretriz que **não** termina em `-tests` (inclusive as de slug livre, como arquitetura) como critério de todo review.
- A base não tem bloco de código nem termo de uma linguagem específica; o que é de Kotlin, Dart ou do projeto vai no complemento do projeto consumidor.
