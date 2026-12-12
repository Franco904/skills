---
name: tdd
description: Desenvolvimento orientado a testes com o ciclo red-green-refactor. Use quando o usuário quiser construir funcionalidades ou corrigir bugs usando TDD, mencionar "red-green-refactor", quiser testes de unidade e/ou integração ou pedir desenvolvimento test-first.
---

# Desenvolvimento Orientado a Testes (TDD)

Filosofia e anti-padrões: ver [REFERENCE.md](REFERENCE.md).

Diretrizes, lidas uma vez no início do primeiro RED: invoque `/fst:guidelines` com os slugs `tests` e `naming`. Na §1.2, com `interface-design` e `comments` (seção "Comentário primeiro").

> **Resumo do processo**: planejamento interativo (§1) → execução AFK (§2–§4). Todo o trabalho roda no contexto principal, que carrega glossário, ADRs e diretrizes e projeta a interface pública com esse contexto inteiro. Os subagentes são só os da revisão (§3, `/fst:verify`).

## Processo

### 1. Planejamento (interativo)

**1.1 Grilling.** Invoque `/grill-me` (modo delivery) sobre a issue, com esta pauta: levantar quais mudanças de interface são necessárias (o quê, não o desenho, que vem na §1.2), comportamentos a testar em ordem de prioridade e o que fica de fora. Ele carrega glossário e ADRs e os atualiza conforme as decisões se fecham.

**Você não pode testar tudo.** Concentre o esforço de teste em caminhos críticos e lógica complexa, não em todos os casos extremos possíveis.

**1.2 Projeto da interface.** Com o plano do grilling, antes de escrever qualquer código:

- [ ] Projete interfaces (`/fst:guidelines interface-design`) visando legibilidade, manutenibilidade e testabilidade — para interfaces não-triviais (novo ponto de injeção, dependência cross-seam, módulo novo), aplique **Design It Twice** ([DIT.md](DIT.md))
- [ ] Escreva o comentário de interface (`/fst:guidelines comments`, seção "Comentário primeiro") antes do primeiro teste
- [ ] Liste os comportamentos a testar (não etapas de implementação), com nomes na linguagem do `GLOSSARY.md`
- [ ] Obtenha uma única aprovação do usuário sobre o plano (interface projetada + comportamentos). Perguntas que bloqueiam o plano são respondidas antes dela; as não bloqueantes seguem como pendências (§4)

**Aprovado o plano, o fluxo é AFK:** não consulte o usuário até a mensagem final (§4). Decisões em aberto viram pendências naquela mensagem.

### 2. Tracer Bullet — RED → GREEN

De "The Pragmatic Programmer": escreva UM teste que confirme UMA coisa sobre o sistema. Este é o seu tracer bullet: fino e demonstrável — prova que o caminho funciona de ponta a ponta.

Para cada comportamento da lista, uma fatia vertical por vez:

**RED** — escreva o teste. Se a interface pública ainda não existir, crie o contrato mínimo para compilar, **sem lógica comportamental**. Rode o teste e confirme: (1) compila, (2) falha — não por erro de sintaxe, mas porque o comportamento ainda não existe. Registre a mensagem de falha exata.

**GREEN** — escreva o código mínimo para o teste passar, nada além. Rode o teste e confirme que passa.

**Nunca refatore enquanto estiver no RED.** Chegue ao GREEN primeiro.

**Regras de parada:**
- RED que não falha pela razão certa após 2 tentativas, ou GREEN que não passa após 3: pare esse comportamento, reverta edições parciais até um estado que compila e siga para os comportamentos independentes. Os dependentes dele são pulados.
- Todo comportamento parado ou pulado entra nas pendências (§4).

### 3. Fechamento: `/fst:verify`

Com todos os comportamentos em GREEN, invoque `/fst:verify`: revisão por dois subagentes, triagem com
refatoração e teste de mutação. Os comentários que contradizem a lista de comportamentos aprovada na §1
não são aplicados e viram pendência.

### 4. Mensagem final

Resuma o que foi feito em poucas linhas, com concisão acima de gramática: o que foi entregue, o que
ficou sem conferir, as decisões que dependem do dev e o que falta. As pendências entram nesses itens:
comportamentos parados ou pulados, com o motivo, e o que a `/fst:verify` registrou. O detalhe fica no
commit, no PR ou no handoff.

Não faça commit: peça permissão ao usuário.

---

## Checklist Por Ciclo

```
[ ] Teste descreve comportamento na linguagem ubíqua, não implementação
[ ] Teste usa apenas interface pública
[ ] Teste sobreviveria a uma refatoração interna
[ ] Código é mínimo para este teste
[ ] Nenhuma funcionalidade especulativa adicionada
[ ] Comentários da revisão triados (§3) e testes verdes após a refatoração
[ ] Teste mata os mutantes plausíveis do trecho refatorado (§3)
[ ] Diff passa no Teste da exclusão da diretriz `comments` (interface e implementação)
```
