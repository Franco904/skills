---
name: retro
description: Retrospectiva de sessões de codificação, que propõe melhorias no environment do agente (checks, diretrizes, AGENTS.md, ponteiros). Use quando o dev pedir `/fst:retro`, em sessão nova, com o id da sessão (ou de várias, vindas de um handoff) ou sem id para a sessão anterior.
disable-model-invocation: true
---

O dev pediu uma **retrospectiva**: sugerir melhorias no **environment** do agente para melhorar
execuções futuras. A saída é concisa (concisão acima de gramática, sem ocultar detalhe importante).

## Passos

1. Invoque `/fst:writing-for-agents`, o guia de escrita dos arquivos que você vai propor.

2. Rode `python3 -I ${CLAUDE_SKILL_DIR}/summarize.py [id ...]`. Sem id, ele resume a sessão anterior à
   atual; com vários ids, resume cada uma. O resumo traz as mensagens do dev, os erros e bloqueios de
   tool, as maiores saídas de tool e os arquivos relidos (~6 KB por sessão, contra 4–7 MB do log).
   Se ele avisar que nada foi extraído, pare e diga ao dev: o formato do log mudou. O log cru
   (`~/.claude/projects/<slug>/*.jsonl`) serve só para conferir a evidência de um item.

3. Transforme **todo** item do resumo em candidato ou descarte-o com o motivo. Candidato tem
   evidência (o item), categoria, mudança e destino. O critério de conclusão é nenhum item sem
   desfecho.

4. Apresente os candidatos por severidade: erro que chegou ao dev, retrabalho, tokens.

## Categorias

- **Navegação:** o agente demorou a achar o arquivo certo, ou há dependência oculta entre arquivos.
  Mudança: **ponteiro de navegação**.
- **Checks automatizados:** o erro cabia num check. Leia primeiro o que o projeto já roda (`make`,
  linter, hooks, workflow de PR/CI): o check desconectado ou quebrado em silêncio é o achado. O projeto
  sem guardrail é achado por si só.
- **Padrões de código:** o revisor deixou passar um erro. A violação **mecânica** (padrão sintático,
  API banida, local de arquivo) ganha **check determinístico, sem exceção**: construa o check em vez
  de escrever a regra. A regra em prosa fica para **julgamento**.
- **AGENTS.md:** instrução que deveria virar diretriz ou check, no projeto ou no escopo global.
- **Economia de tool calls:** tool call cara que uma alternativa barata substitui.
- **No-ops:** instrução que não muda o comportamento do agente. A regra cobrada por check cabe em
  **uma linha**, sem explicação do porquê; o exemplo volumoso sai.
- **Acesso à informação:** a informação crucial não estava ao alcance do agente (log do servidor de
  dev, acesso somente leitura a serviço de terceiros).
- **Devolução ao dev:** o agente parou para o dev conferir, aprovar ou executar algo que uma
  permissão, um hook ou um check dispensaria. Cada devolução é carga cognitiva do dev.

## Destino

- **Check** (mecânico): projeto consumidor.
- **Regra que cita termo, tipo ou caminho** do projeto: complemento do projeto consumidor.
- **Julgamento agnóstico** de linguagem: base do plugin. O agente redige a issue e o dev a aprova
  antes de qualquer publicação.
- O projeto consumidor aplica a mudança na hora, sem esperar a base.

## Referência

### Implementação × revisão

O agente de implementação sofre a maior **pressão de contexto**: explora, escreve e depura. O agente
de revisão recebe um diff, sem explorar. Por isso o revisor impõe os padrões de código, não o
implementador.

### Arquivos

- `AGENTS.md`: entra no contexto de todo agente. Deve ter só **ponteiros de navegação** e o que é
  específico de como o agente trabalha.
- Diretriz (base do plugin e complemento do projeto): lida pela `/fst:guidelines`, na implementação
  ou na revisão conforme o slug. O ponteiro de navegação entra quando passa de 1.000 linhas.
- Docs diversas: referência apontada por outros arquivos. Procure o doc existente antes de criar um.
- Skills: o doc cuja description entra no contexto, ou o comando invocado pelo dev.
