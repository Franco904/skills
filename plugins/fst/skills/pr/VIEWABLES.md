# Visualizáveis do Resumo

Menu para a seção **Resumo** do PR. Escolha o **menor** visual que torna o ponto central claro, ponha-o
ao lado da frase curta que ele sustenta e mantenha só as chamadas, arquivos, props, estados e fronteiras
que o revisor precisa para entender a mudança. Um visual costuma bastar; vários raramente.

O menu e a orientação de posicionamento vêm do skill `show-me` de [Dex Horthy](https://github.com/dexhorthy)
(humanlayer), adaptados a um diff em vez de uma conversa ao vivo.

| Quando o ponto é…                                   | Use                                |
|-----------------------------------------------------|------------------------------------|
| lógica ou algoritmo                                 | pseudocódigo                       |
| fluxo de execução em runtime                        | árvore de chamadas                 |
| estrutura de UI, com estado e fronteiras de módulo  | árvore de componentes              |
| responsabilidade de arquivos ou refactor amplo      | árvore de arquivos rasa            |
| interação entre componentes ou fluxo de dados       | Mermaid (`sequenceDiagram`)        |
| o que muda, com a forma ao redor já existente       | `diff` no formato do tópico        |
| bloco quase todo novo, ou forma-alvo copiável       | o bloco inteiro                    |

## Exemplos

Pseudocódigo (lógica):

```text
on(salvar)
  se o conteúdo não mudou
    devolve o resultado em cache
  grava o novo conteúdo
  devolve o resultado atualizado
```

Árvore de chamadas (fluxo):

```text
enviarFormulario
  criarAtendimento
    persistirPreferencias
    registrarInteracao
  navegarParaAtendimento
```

Diff de árvore de chamadas (a forma já existe):

```diff
 enviarFormulario
   criarAtendimento
     persistirPreferencias
+    notificarCheckIn
     registrarInteracao
-  navegarParaAtendimento
+  navegarParaAtendimento
+    assinarEventos
```

Árvore de arquivos (layout):

```text
clientes/
├── presentation/   # estado e eventos de tela
├── application/    # casos de uso
└── infra/          # fontes de dados
```

Mermaid (interação):

```mermaid
sequenceDiagram
    participant Corretor
    participant Tela
    participant UseCase
    Corretor->>Tela: confirma check-in
    Tela->>UseCase: registra
    UseCase-->>Tela: Estadia em andamento
```
