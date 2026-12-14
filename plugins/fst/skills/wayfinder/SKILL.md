---
name: wayfinder
description: Conduz um Épico grande demais para uma sessão, resolvendo uma decisão (Discovery) por vez no GitHub e derivando as issues de entrega (Delivery) conforme o escopo fica claro.
disable-model-invocation: true
---

O `wayfinder` faz o papel de `grill-me`, `to-epic` e `to-issues` quando o trabalho tem mais decisões em aberto do que cabem em uma sessão. O Épico é publicado logo no início e evolui a cada decisão, em vez de ser escrito só no fim.

## Estrutura

O **Épico** segue o template em [EPIC-FORMAT.md](../to-epic/EPIC-FORMAT.md). As filhas dele são de duas categorias:

- **Discovery**: uma pergunta a responder. É resolvida aqui e fecha com a decisão registrada em comentário.
- **Delivery**: uma fatia vertical a construir (história, tarefa ou atividade). É criada por `/fst:to-issues`, resolvida com `/fst:tdd` em outra sessão e fecha com o merge do PR.

Tipos, labels, issue pai e bloqueios: siga [GITHUB.md](../to-issues/GITHUB.md).

### Issue de Discovery

O título é a pergunta. O corpo traz só o contexto necessário para respondê-la em uma sessão:

```markdown
### Questão
<a decisão a tomar e por que ela importa para o Épico>
```

Crie a issue quando a pergunta já puder ser formulada com precisão, mesmo que esteja bloqueada por outra. Enquanto ela for vaga, registre-a em **Em aberto**, no corpo do Épico.

Escolha como resolver conforme a pergunta:

- **Conversa** (HITL, o padrão): invoque `/fst:grill-me`. As respostas são do usuário, nunca suas.
- **Protótipo** (HITL): invoque `/fst:prototype` quando a dúvida for como algo deve parecer ou se comportar. Linke o protótipo na issue.
- **Pesquisa** (AFK): despache um subagente quando a resposta depender de documentação, API de terceiros ou outra fonte externa.
- **Ação manual** (HITL ou AFK): para o que precisa ser feito antes de decidir, como obter acesso a um serviço. Faça o que conseguir e entregue ao usuário um checklist do restante.

## Processo

Sem um Épico como argumento, abra um. Com um Épico (número ou URL), continue-o.

Ao falar com o usuário, cite as issues pelo título com link, não só pelo número.

### 1. Abrir o Épico

1. **Defina o problema e a solução.** Invoque `/fst:grill-me` (modo discovery) até fechar Descrição, Solução e Não Escopo.
2. **Levante as decisões em aberto.** Continue o grilling em largura: percorra todas as áreas do Épico antes de aprofundar em uma. Se tudo couber nesta sessão, pare e recomende seguir com `/fst:to-epic`.
3. **Valide.** Mostre o corpo do Épico e a lista de issues de Discovery, com os bloqueios entre elas. Ajuste até o usuário aprovar.
4. **Publique.** Crie o Épico, depois as issues de Discovery como filhas, depois os bloqueios.
5. **Derive o que já está decidido.** Se parte do Épico não depender de nenhuma Discovery, invoque `/fst:to-issues` para essa parte.
6. **Pesquise.** Despache em paralelo um subagente por issue de pesquisa desbloqueada e feche cada uma conforme os passos 3 a 5 de "Continuar o Épico".

Encerre a sessão aqui. As demais issues de Discovery ficam para as próximas sessões.

### 2. Continuar o Épico

Resolva uma issue de Discovery por sessão. Outras sessões podem estar editando o mesmo Épico: releia o corpo dele logo antes de alterá-lo.

1. **Escolha a issue.** Leia o corpo do Épico e use a issue que o usuário indicar ou a primeira disponível: aberta, sem responsável e sem bloqueio aberto.

   ```bash
   gh api --paginate repos/{owner}/{repo}/issues/<number do Épico>/sub_issues -q '
     .[] | [.labels[].name] as $labels
     | select(.state == "open" and .type == null and (.assignees | length) == 0)
     | select($labels | index("Discovery"))
     | select($labels | any(. == "História" or . == "Tarefa" or . == "Atividade") | not)
     | select(.issue_dependencies_summary.blocked_by == 0)
     | [.number, .title] | @tsv'
   ```

   Atribua a issue ao usuário antes de começar, para que outra sessão não a pegue. Se não houver nenhuma disponível, vá para "Concluir o Épico".
2. **Resolva-a** do modo adequado à pergunta. Leia as issues relacionadas conforme precisar.
3. **Registre a decisão.** Comente a resposta na issue, feche-a e acrescente uma linha em **Decisões**, no Épico.
4. **Atualize o Épico.** Transforme em issue de Discovery o que a decisão permitiu formular, retirando-o de **Em aberto**. Se o escopo mudou, edite as seções afetadas e comente o motivo no Épico com o prefixo `Errata: `. Feche como não planejada (`not planned`) a issue que saiu do escopo e registre-a em **Não Escopo**, com o motivo.
5. **Derive a entrega.** Se a decisão deixou alguma parte pronta para construir, invoque `/fst:to-issues` para ela.

### 3. Concluir o Épico

Sem issue de Discovery disponível, informe ao usuário o que falta:

- **Discovery bloqueada ou com responsável**: quais são e o que as segura.
- **Em aberto com itens**: faça um grilling sobre eles, para virarem issue de Discovery ou irem para **Não Escopo**.
- **Só Delivery aberta**: o discovery terminou. Liste as issues prontas para `/fst:tdd`.
- **Nada aberto**: proponha fechar o Épico.
