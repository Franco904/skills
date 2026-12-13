# Nomes

De "A Philosophy of Software Design" (Ousterhout), capítulo 14 ("Choosing Names"): um bom nome cria na
mente do leitor uma imagem do que a entidade é. Um nome mal escolhido obriga o leitor a abrir a
implementação ou o leva a supor errado. Quando o conceito é de domínio, o nome é o termo do glossário
do projeto. A escada nome → comentário está na diretriz `comments`.

## Precisão

O nome diz o que a entidade é, sem deixar lacuna para a suposição do leitor. Um nome **vago** (`data`,
`result`, `status`, `flag`) não descreve a entidade. O nome de uma letra existe só no conjunto fechado
`i`, `j`, `k` (índice de loop), `e` (exceção ou erro capturado) e `v` (valor); o parâmetro de tipo
(`T`, `K`) fica fora do conjunto. Se nenhum nome preciso cabe, a entidade não tem um propósito único:
volte à diretriz `interface-design`. `getEstadiaStatus` diz o que `getStatus` deixa em aberto.

## Consistência

Cada conceito tem um único nome, e cada nome tem um único conceito. Dois nomes para o mesmo conceito
são **sinônimos**, e isso inclui um termo diferente do usado no glossário do projeto. Um nome usado
para dois conceitos é **ambíguo**. O termo que o glossário manda evitar (a entrada `_Evitar_`, de uma só palavra) não deve aparecer em
nome declarado; o nome composto que usa o termo canônico da entrada não a viola. O `_Alias de código_`
documenta legado e fica fora da regra.

## Palavras extras

Toda palavra no nome acrescenta informação, e o detalhe a mais é ruído para os chamadores: `imovel`, não
`imovelData`; a classe com uma única implementação não ganha sufixo de implementação. O termo do glossário já
diz o que a entidade é.

## Nome simples

Todo tipo é referenciado pelo nome simples, com `import` no topo. O nome totalmente qualificado no
corpo não aparece, e o conflito de nome se resolve com alias de import.

## Red flags

| Red flag                    | Severidade                                |
|-----------------------------|-------------------------------------------|
| Nome ambíguo                | `[must fix]`                              |
| Nome sinônimo               | `[should fix]`                            |
| Nome vago                   | `[should fix]`                            |
| Nome qualificado no corpo   | `[should fix]`                            |
| Palavra extra               | `[nitpick]`                               |
| Nome difícil de escolher    | code-smell de design, arrumar ao escrever |
