# Comentários

De "A Philosophy of Software Design" (Ousterhout), capítulos sobre comentários (12, 13, 15 e 16): um
comentário diz ao leitor o que o código não consegue dizer. O objetivo é reduzir, para o chamador, dois
sintomas de complexidade: a **carga cognitiva** (quanto ele precisa saber para usar o módulo) e os
**desconhecidos desconhecidos** (o que ele precisa saber e só descobriria lendo a implementação).

## Nome antes de comentário

A escada é: primeiro o nome, depois o comentário. Se o comentário só existe para explicar o que um
identificador (variável, parâmetro, função, classe) significa, renomeie o identificador e remova o
comentário. Quando o conceito é de domínio, o nome vem do glossário do projeto (diretriz `naming`).
O comentário fica só com o que nenhum nome curto consegue carregar de maneira concisa e óbvia.

## Comentário de interface

Usa a convenção de documentação da linguagem e fica logo acima da declaração pública. Descreve a parte
da interface (diretriz `interface-design`) que a assinatura não mostra.

É obrigatório quando ao menos um _gatilho_ se aplica:

- significado de nulo, de um booleano ou de um valor sentinela;
- degradação ou mascaramento (diretriz `error-handling`, passo 2);
- efeito colateral não óbvio pelo nome;
- pré-condição ou garantia de que o chamador depende (idempotência, thread-safety, pureza,
  determinismo);
- metainformação de valor, seja de parâmetro ou de retorno (unidade de medida, precisão decimal, fuso
  horário);
- o porquê de uma escolha que surpreenderia o chamador.

Quando nenhum gatilho se aplica, a declaração fica sem comentário. O chamador deve conhecer cada
degradação sem abrir o corpo: a degradação que só aparece no corpo, em comentário de implementação, é
invisível a ele.

## Comentário de implementação

Fica dentro do corpo, logo acima do trecho, e explica **o quê** (o propósito de um bloco, em nível mais
alto que o código) ou **por quê** (garantia preservada, alternativa descartada, armadilha da
biblioteca ou da plataforma). O contrato (significado de nulo, degradação, efeito colateral) vai para o
comentário de interface, porque o chamador não lê o corpo.

- **O quê que cabe num nome:** o bloco vira função ou valor nomeado (Nome antes de comentário). O
  comentário de o quê fica para o propósito que nenhum nome curto carrega.
- **Armadilha externa × contorno próprio:** o porquê documenta a armadilha **externa**, que o código
  não controla (biblioteca, plataforma, API de terceiro), como um SDK que não sinaliza um estado principal
  ou efeito colateral. O contorno de um problema **próprio**, como um ciclo de dependência ou
  uma checagem fora do lugar que a ferramenta de análise não reconhece, deve ser corrigido na causa:
  o comentário não é licença para mantê-lo.

## Teste da exclusão

- **Exclua o comentário.** Se o chamador não perde nenhuma informação que já não estivesse na
  assinatura ou no código, o comentário era repetição: remova-o.
- **Exclua o corpo.** Se, vendo só a assinatura e o comentário de interface, o chamador ainda
  precisaria abrir a implementação para usar o método corretamente, falta um gatilho no comentário.
  Isso é um desconhecido desconhecido.
- **Exclua o contorno.** Se o código pode ser reestruturado para o comentário de porquê deixar de ser
  necessário, o contorno era próprio: reestruture e remova o comentário.

Se o comentário de interface precisa descrever a implementação para ser entendido, o módulo está raso
(diretriz `interface-design`).

## Comentário primeiro

Escreva o comentário de interface junto com a assinatura, antes da implementação. Se ele não sai curto,
o problema está na interface: volte à diretriz `interface-design`.

## Manutenção

- **O código é a fonte da verdade.** Todo comentário, de interface ou de implementação, vive no código.
  Repetir a explicação no commit ou na PR é aceitável; deixá-la só lá, não.
- **Proximidade:** o comentário fica logo acima do código que ele descreve.
- **Fonte única:** cada explicação fica em um único lugar do código. Quando não há lugar óbvio, como uma
  decisão que cruza módulos, ela vai para um ADR.
- **O comentário acompanha o código:** o diff que muda um fato documentado atualiza o comentário de
  interface no mesmo commit, para não mentir aos chamadores.
- **Sem número de issue** no comentário versionado: o rastro vive no git.
- **TODO não é comentário.** O trabalho pendente vai para a lista de comportamentos da `tdd` ou para uma
  issue de débito técnico, nunca para o código.
- **Código comentado é removido;** o histórico vive no git.
- **O comentário comum não substitui o de documentação** acima de declaração pública: ali o comentário é
  de documentação (se há gatilho) ou vira nome. A declaração privada não leva comentário de
  documentação.
- **Antes do commit**, o diff passa no teste da exclusão: toda declaração pública com gatilho tem
  comentário de interface, todo trecho cujo o quê ou por quê não é óbvio tem comentário de
  implementação, e não há TODO.

## Red flags

| Red flag                                                           | Severidade                                |
|--------------------------------------------------------------------|-------------------------------------------|
| Comentário de interface desatualizado (Manutenção)                  | `[must fix]`                              |
| Degradação ausente ou fora do comentário de interface              | `[must fix]`                              |
| Outro gatilho sem comentário de interface                          | `[should fix]`                            |
| Contrato em comentário de implementação                            | `[should fix]`                            |
| Detalhe de implementação em comentário de interface                | `[should fix]`                            |
| Nome explicado por comentário                                      | `[should fix]`                            |
| Comentário que justifica um contorno próprio                       | `[should fix]`                            |
| Rótulo de seção (o quê que cabe num nome)                          | `[should fix]`                            |
| TODO no diff                                                       | `[should fix]`                            |
| Código comentado                                                   | `[should fix]`                            |
| Explicação só no commit ou na PR                                   | `[should fix]`                            |
| Comentário que repete a assinatura ou o código                     | `[nitpick]`                               |
| Comentário difícil de escrever (Comentário primeiro)               | code-smell de design, arrumar ao escrever |
