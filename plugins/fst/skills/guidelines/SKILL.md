---
name: guidelines
description:
  Diretrizes de engenharia do projeto, base do plugin mais complemento do projeto consumidor. Use antes de escrever, refatorar ou revisar código, passando os slugs das diretrizes que a tarefa toca (ex.: `interface-design`, `error-handling`, `naming`).
---

Cada diretriz é identificada pelo **slug** (`interface-design`), nunca pelo número do arquivo. Para
cada slug recebido:

1. **Base:** leia `${CLAUDE_SKILL_DIR}/<slug>.md`, se existir. É a regra comum a todos os projetos,
   em termos agnósticos de linguagem.
2. **Complemento do projeto consumidor:** leia o arquivo de `docs/guidelines/` cujo nome termina em `<slug>.md`,
   se existir. Ele traz o que é da linguagem ou do projeto. Quando contradiz a base, o projeto consumidor prevalece.
3. **Slug sem nenhum dos dois:** ignore em silêncio.

Slug terminado em `-tests`: aplique a diretriz só se o `## Escopo` dela cobrir os arquivos da
tarefa. O slug `tests` vale para toda diretriz terminada em `-tests`.

Sem slug, leia toda diretriz que não termina em `-tests`: é o que a revisão de código aplica.

A regra de uma linha costuma ter check automatizado no projeto consumidor, e a mensagem da falha traz a correção
que deve ser aplicada.

O critério de conclusão é ter lido a base e o complemento de cada slug pedido antes da primeira
edição ou do primeiro comentário.
