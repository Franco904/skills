---
name: to-issues
description: Deriva um épico em issues independentes no GitHub usando fatias verticais (tracer bullets). Use quando o usuário quiser converter um épico em issues, criar issues de implementação, ou decompor o trabalho em histórias de usuário e tarefas.
---

## Processo

### 1. Coletar contexto

Trabalhe a partir do que já está no contexto da conversa. Se o usuário passar uma referência de issue (número, URL ou caminho) como argumento, busque-a no GitHub e leia o corpo completo e os comentários.

### 2. Explorar a base de código (opcional)

Se você ainda não explorou a base de código, faça isso para entender o estado atual do código. Títulos e descrições de issues devem usar o vocabulário do glossário de domínio do projeto (`GLOSSARY.md`) e respeitar quaisquer ADRs na área que você está tocando.

### 3. Rascunhar as fatias verticais

Decomponha o épico em issues do tipo **tracer bullet**. Cada issue é uma fatia vertical fina que corta e "ilumina" TODAS as camadas de integração de ponta a ponta (ex.: presentation, domain, data, external) — NÃO uma fatia horizontal de uma única camada.

As issues podem ser classificadas como **HITL** (*Human In The Loop*) ou **AFK** (*Away From Keyboard*). Issues HITL requerem interação humana, como uma decisão arquitetural ou uma revisão de design. Issues AFK podem ser implementadas e mergeadas sem interação humana. Prefira AFK sempre que possível.

Use este guia de decisão para determinar o tipo da issue:
- **História de usuário**: descreve uma solução de um problema do ponto de vista do especialista de domínio;
- **Tarefa**: descreve uma ação pontual e específica, complementar às histórias, ou atende a uma necessidade técnica identificada (ex: dívida técnica, configuração de infraestrutura).

Use histórias de usuário para a maioria dos casos.

Quando uma história ou tarefa for complexa demais para uma sessão, divida-a em **atividades**: fatias verticais menores, filhas dela. É opcional. Se a issue de origem já for uma história ou tarefa, derive só atividades.

<vertical-slice-rules>
- Cada fatia entrega um caminho estreito, mas COMPLETO por todas as camadas relevantes (UI, casos de uso, lógica de negócio, dados)
- Uma fatia concluída é demonstrável ou verificável por conta própria
- Prefira muitas fatias finas a poucas fatias grossas
</vertical-slice-rules>

### 4. Validar com o usuário

Apresente a decomposição proposta como uma lista numerada. Para cada fatia, mostre:

- **Título**: nome descritivo e curto
- **Tipo**: História de Usuário / Tarefa / Atividade (com a história ou tarefa pai)
- **HITL / AFK**
- **Bloqueada por**: quais outras issues precisam ser concluídas antes (se houver)

Pergunte ao usuário:

- A granularidade parece adequada? (muito grossa / muito fina)
- As dependências entre issues estão corretas?
- Alguma issue deve ser mesclada ou dividida?
- As classificações HITL e AFK estão corretas?

Itere até o usuário aprovar a decomposição.

### 5. Entrega

Publique cada fatia aprovada como issue no GitHub, seguindo [GITHUB.md](GITHUB.md) e o template abaixo:

1. Crie as issues com o tipo aprovado, bloqueadoras primeiro.
2. Preencha o campo nativo **Parent issue** de cada uma: o épico, para história e tarefa; a história ou tarefa, para atividade.
   Sem épico de origem, as histórias e tarefas ficam sem pai.
3. Registre cada bloqueio aprovado no campo nativo **Blocked by** da issue bloqueada.
   O GitHub preenche o **Is blocking** da bloqueadora.
4. Confira no GitHub que o pai e os bloqueios de cada issue correspondem à decomposição aprovada, e corrija o que divergir.
5. Informe a lista de issues criadas, com título e link.

Pai e bloqueios ficam só nesses campos, não no corpo da issue.

NÃO feche a issue pai (épico, história ou tarefa) nem altere o corpo dela.

---

<issue-template>

### Descrição

Uma descrição concisa desta fatia vertical. Descreva o comportamento de ponta a ponta, não a implementação camada por camada.

Se se tratar de uma história de usuário, use o formato:

> Como *ator*, eu quero *funcionalidade*, para que *benefício*.

<user-story-example>
> 1. Como médico da ESF, eu quero ver os dados de folha de rosto do meu paciente, para que eu possa tomar decisões mais bem informadas sobre avaliação e plano na consulta
</user-story-example>

### Critérios de Aceitação

1. - [ ] Quando..., o texto deve ser exibido...
2. - [ ] Não deve ser possível dispensar a dialog...

### Não Escopo
Uma descrição das coisas que estão fora do escopo desta issue.

### Documentação
Link para a documentação externa do projeto consolidada, se aplicável.

### Protótipo
Link para o Figma de um protótipo de alta fidelidade da solução, se aplicável.

### Decisões de Implementação

Uma lista de decisões de implementação que foram tomadas. Pode incluir:
- Os módulos que serão construídos/modificados
- As interfaces desses módulos que serão modificadas
- Esclarecimentos técnicos do desenvolvedor
- Decisões arquiteturais
- Mudanças de schema
- Contratos de API
- Interações específicas

NÃO inclua caminhos de arquivo específicos ou trechos de código. Eles podem ficar desatualizados rapidamente.
Exceção: se um plano produziu um trecho que codifica uma decisão com mais precisão do que a prosa consegue (máquina de estados, reducer, schema, formato de tipo), incorpore-o dentro da decisão relevante e note brevemente que veio de um plano. Reduza às partes ricas em decisão — não uma demo funcional, apenas os trechos importantes.

### Decisões de Teste

Uma lista de decisões de teste que foram tomadas. Inclua:
- Uma descrição do que torna um teste bom (teste apenas comportamento externo de negócio, não detalhes de implementação)
- Quais módulos serão testados
- Estado da arte para os testes (ou seja, tipos similares de testes na base de código)

### Branch
`feature/nome-da-feature`

### Referência
[Inserir link da referência]

</issue-template>
