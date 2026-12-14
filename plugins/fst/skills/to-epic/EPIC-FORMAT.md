# Formato do Épico

Usado por `to-epic` e `wayfinder`. O corpo descreve sempre o estado atual do Épico. Quando o escopo mudar, edite a seção afetada e registre o motivo em um comentário prefixado com `Errata: `.

As histórias e tarefas não são listadas no corpo: elas são as issues filhas.

<epic-template>

### Descrição
Um resumo do problema de negócio que o usuário está enfrentando.

### Solução
A solução para o problema, especificando a motivação e objetivos na perspectiva do usuário.

### Decisões
(Somente `wayfinder`.) Uma linha por Discovery fechada. O detalhe fica na issue:

- [Título da issue](link): resumo da decisão em uma linha

### Em aberto
(Somente `wayfinder`.) Dúvidas dentro do escopo que ainda não dá para formular como uma pergunta precisa.

### Não Escopo
Uma descrição das coisas que estão fora do escopo deste épico.

### Notas Adicionais
Quaisquer notas adicionais sobre a funcionalidade.

</epic-template>
