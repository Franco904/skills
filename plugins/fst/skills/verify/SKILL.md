---
name: verify
description: Fechamento de uma implementação, com revisão por dois subagentes, triagem com refatoração e teste de mutação. Use ao concluir alteração em código de produção, dentro ou fora do TDD.
---

# Verificação de uma implementação

O gatilho é o diff tocar código de produção: o diff só de documentação dispensa esta skill. O contexto
principal executa os passos 2 e 3, e só a revisão do passo 1 roda em subagentes.

## Processo

### 1. Revisão independente: dois subagentes em paralelo

Despache os dois na mesma mensagem, cada um carregando `/fst:review-code` **sem fixed point** (trabalho
não commitado), um com o escopo `prod` e outro com o escopo `test`. O contexto novo remove o
viés de quem escreveu o código. Instrua ambos a:

- conferir o diff contra a issue, os critérios de aceitação e o plano, quando existirem (ver abaixo);
- revisar só o escopo recebido, a partir da raiz do projeto (caminho absoluto, informado no prompt;
  comandos git com `git -C <raiz>`);
- apenas ler: nenhuma edição de arquivo;
- devolver os comentários no formato do `review-code`.

**Issue e critérios.** A `verify` deve localizar a issue (citada na branch, nos commits ou no PR, via
`gh`; ou informada pelo dev) e passar no prompt de ambos o texto da issue, os critérios de aceitação e o
plano, quando existirem. Sem issue, o prompt deve avisar que não há critérios, e o revisor deve
sinalizá-lo na revisão.

**Fixed point.** A `verify` só vê o não commitado. Se a branch tem commits anteriores da mesma tarefa,
a mensagem final deve dizer que eles não foram revisados; o dev pode pedir a revisão da branch toda.

Mantenha o prompt curto: os subagentes descobrem diretrizes e glossário por conta própria. O diff sem
arquivo de teste dispensa o subagente `test` e registra a ausência de teste como pendência; o diff só
de teste dispensa o `prod`.

### 2. Triagem e refatoração

Junte os comentários dos dois subagentes. O contexto principal aplica a refatoração, guiado por eles e
por estes candidatos:

- **Duplicação** → extraia função ou classe
- **Métodos longos** → divida em auxiliares privados, mantendo os testes na interface pública
- **Módulos rasos** → combine ou aprofunde
- **Obsessão por primitivos** → introduza objetos de valor
- **Nome vago, sinônimo ou ambíguo** → renomeie (diretriz `naming`)
- **Código existente** que o novo código revela como problemático

| Etiqueta       | Ação                                                                                                                                                     |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `[must fix]`   | Aplique                                                                                                                                                  |
| `[should fix]` | Aplique, se dentro do diff; fora do diff vira pendência                                                                                                  |
| `[nitpick]`    | Aplique se trivial e sem risco (renome, comentário); o restante vira pendência                                                                           |
| `[question]`   | Resolva consultando código, glossário e ADRs e trate o resultado como `[should fix]`; sem resposta, não aplique e registre a suposição mantida como pendência |

- Houve `[must fix]` aplicado: a `verify` deve re-revisar uma única vez, com um subagente por escopo
  (`prod`/`test`), só os arquivos tocados pela triagem. Sem 2º ciclo completo: o resultado da
  re-revisão vira triagem direta, sem nova re-revisão.
- O comentário que aponta divergência entre critério de aceitação e a implementação aceita por acordo
  não é aplicado: vira pendência, e a mensagem final deve lembrar o dev de atualizar a issue (uma linha).
- O comentário que contradiz o plano aprovado (a lista de comportamentos da `tdd`, quando houver) não é
  aplicado e vira pendência.
- O teste só muda para cumprir diretriz de teste, sem alterar o que ele verifica. Rode os testes
  relevantes após cada etapa de refatoração; ao fim, todos passando.

### 3. Teste de mutação manual

Sobre o código **já refatorado**, restrito aos trechos tocados e que têm teste, prove que os testes não
são vazios, mutação por mutação, sempre revertendo antes da próxima. Ver [MUTATION.md](MUTATION.md).

1. Faça uma mutação plausível no código de produção.
2. Rode o teste: ele deve falhar (mutante morto). Se passar (mutante sobrevivente), o teste está fraco:
   reforce a asserção, no máximo 2 vezes por mutante; se ainda sobreviver, registre como pendência e
   siga.
3. Reverta a mutação e confirme que o teste volta a passar.
4. Repita para os mutantes plausíveis do trecho.

O reforço de asserção não volta à revisão. O trecho tocado sem teste vira pendência.

**Teste instrumentado.** A mutação cobre também o teste instrumentado alterado. Sem device ou emulador
disponível, a `verify` não deve ignorá-lo: deve listar na mensagem final os testes instrumentados
alterados como "mutação não rodada".

### 4. Mensagem final

Termine com um resumo curto, com concisão acima de gramática: o que foi entregue, o que ficou sem conferir, as
decisões que dependem do dev e o que falta. As pendências entram nesses itens: `[question]` sem resposta
com a suposição mantida, comentário que contradiz o plano, `[should fix]` fora do diff e `[nitpick]` não
aplicados, mutante sobrevivente, trecho sem teste, teste instrumentado com "mutação não rodada", commits anteriores
da branch não revisados e issue a atualizar por divergência de critério de aceitação. O detalhe fica no commit, no PR ou no handoff.

Não faça commit: peça permissão.
