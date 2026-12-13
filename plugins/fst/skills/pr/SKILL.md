---
name: pr
description: Gera o corpo de um PR seguindo o template do projeto (ou o `pull_request_template.md` desta skill): resumo com o menor visual que mostra a mudança, evidência antes/depois, plano de QA ponta-a-ponta derivado do tracer bullet da issue (ou do diff, sem issue) e criticidade do merge. Abre o PR no repositório (ou edita o existente). Use quando o usuário quiser abrir um PR, gerar o corpo de um PR ou criar o plano de QA de uma entrega.
argument-hint: "Número da issue (opcional) e branch de destino? (ex: 1442 main)"
---

## Invocação

`/pr [issue-number] [target-branch]`

- `[issue-number]`: número da issue GitHub. Se omitido, inferir do nome da branch (ex:
  `issue-1422` → #1422). Se não for possível inferir, perguntar ao usuário; se o usuário disser que não há issue, seguir sem issue (ver abaixo).
- `[target-branch]`: branch de destino do PR. Default: branch padrão do repositório (`gh repo view --json defaultBranchRef -q .defaultBranchRef.name`).
- Se o usuário pedir para **editar um PR existente** (ex.: "edita o PR 6097"), buscar o corpo atual com `gh pr view <n> --json body,baseRefName` e usar a base real do PR como `target-branch`.

**Sem issue:** pule `gh issue view`, derive o plano de QA do diff e dos commits, e remova do template as linhas `closes`/`fixes`.

---

## Concisão (obrigatório)

O PR é lido por revisor e QA com pouco tempo. Seja **extremamente conciso** em todas as seções; priorize concisão em detrimento de gramática, sem preâmbulo. Use a linguagem do domínio do `GLOSSARY.md`.

- **Resumo:** um visual e, se o motivo não for óbvio, 1–3 frases (causa, se bug). Sem listar cada método/arquivo modificado ou removido.
- **Desconhecidos desconhecidos:** só o que o revisor não inferiria do diff (arquivo-chave, mudança de comportamento). Tipicamente 1–5 bullets.
- **Plano de QA:** um bullet de uma linha por cenário, agrupando cenários parecidos (ex.: "GPS desligado / permissão negada"). Tipicamente 3–6 bullets. Pré-condição comum vai numa linha antes da lista, não repetida em cada cenário.
- Não justifique ausência de testes, nem detalhe nomes internos, nem repita o que já está no diff.

---

## Processo

### 1. Coletar contexto

```bash
git branch --show-current                        # nome da branch atual
git log <target-branch>...HEAD --oneline         # commits da branch
git diff <target-branch>...HEAD --stat           # arquivos alterados
```

Buscar a issue no GitHub com `gh issue view <issue-number>` (quando houver). Extrair:

- Descrição e história de usuário
- Critérios de Aceitação
- Seção "Decisões de Implementação" (tracer bullet)
- Seção "Decisões de Teste"

### 2. Seção Resumo

Escolher o **menor** visual que torna o ponto central claro, colocado ao lado da frase curta que ele sustenta. Menu e exemplos em [VIEWABLES.md](VIEWABLES.md); ler só quando o diff for além de uma mudança trivial.

### 3. Seção Escopo

Responder às duas perguntas do template comparando os critérios de aceite da issue (sem issue, os commits) com o diff. Só preencher o checklist "Caso a resposta seja sim…" quando alguma resposta for sim; caso contrário, deixar apenas as respostas.

### 4. Seção Evidência

Mostrar **antes e depois** com o que existe de concreto, na ordem de força:

1. **Captura de tela**, quando a mudança é visual. Com alvo de captura no projeto consumidor (ex.: `make screenshot`, que salva em `qa/`) e aparelho conectado (`adb devices`), o agente captura o depois (e o antes, se ainda houver como). O `make video` espera o Enter do dev: só o dev o roda. Arquivo local não entra no corpo pelo `gh`: a mensagem final deve pedir ao dev que arraste os arquivos de `qa/` para a descrição do PR, com o caminho de cada um. Sem alvo ou aparelho, pedir a captura ao dev; o agente não deve inventá-la.
2. **Execução:** o teste que falhava e agora passa (do ciclo red-green da `tdd`, ou rodado agora), em pseudocódigo, mais a saída relevante.

O agente só deve incluir evidência que ele viu rodar ou que o dev forneceu. Sem evidência disponível, ou diff sem efeito observável (só docs, scripts), preencher a seção com `–`.

### 5. Seção Desconhecidos desconhecidos

O que o revisor não saberia perguntar olhando só o diff:

- Listar decisões de implementação não-óbvias (das "Decisões de Implementação" da issue, quando houver)
- Sinalizar ADRs em `docs/adr/` seguidos ou criados nesta entrega
- Sinalizar desvios em relação aos CAs originais (se houver)
- Apontar arquivos-chave que merecem atenção extra do revisor

Só isso. Se não houver nada a destacar, preencher a seção com `–`.

### 6. Seção Plano de QA

Se a issue orientar que não haverá teste, ou o diff não afetar o código de produção (ex: só docs/ ou scripts/), preencher a seção com `–` (ou uma linha dizendo que não há impacto para QA) e pular esta etapa.

Caso contrário, derivar o fluxo ponta-a-ponta a partir do tracer bullet da issue (ou, sem issue, do diff). Gerar como lista de bullet points (não usar tabela), um item por cenário, no formato:

- **Cenário**: pré-condição → ação → resultado esperado

Use as categorias abaixo como checklist — inclua só as que o diff realmente afeta; omita (sem mencionar) as que não se aplicam:

| Categoria           | O que testar                                                     |
|---------------------|------------------------------------------------------------------|
| Caminho feliz       | Fluxo principal completo conforme tracer bullet                  |
| Estado vazio        | Sem dados pré-existentes ou lista vazia                          |
| Erro de comunicação | Falha na comunicação com serviço externo (timeout, erro de rede) |
| Dados inválidos     | Formulários com campos ausentes, formatos incorretos, limites    |
| Navegação           | Botão voltar, interrupção e retomada do fluxo                    |
| Sessão expirada     | Usuário não autenticado ou sessão inválida                       |
| Edge cases de dados | Campos opcionais ausentes, valores limítrofes, strings longas    |
| Impactos laterais   | Outros fluxos afetados pelas mudanças do diff (se aplicável)     |

### 7. Criticidade do Merge (alerta no topo)

O topo do corpo traz um só alerta, o do template que vale (o outro sai): `[!CAUTION]` para porta de mão única, `[!NOTE]` para mão dupla. Ele orienta quanto cuidado o merge pede, inclusive se há revisão humana depois dos checks e da revisão automática.

- **Mão dupla:** o merge é barato de reverter.
- **Mão única:** ação destrutiva ou decisão difícil de desfazer (schema ou migração de banco, exclusão de dado, contrato público, build e dependências, permissão e segurança, sincronização).
- **Raio de impacto:** uma palavra para o alcance do que pode quebrar (ex.: "layout", "sincronização", "consumidores da API").
- Opcional, uma linha: o que pode quebrar. Considerar todas as possibilidades, mas listar só as plausíveis.

### 8. Gerar o arquivo e abrir o PR

Salvar como `pr-<branch-name>.md` na raiz do repositório (trocar `/` por `-` no nome da branch), usando a estrutura exata do template. Fonte do template, em ordem:

1. `.github/pull_request_template.md` do repositório, se existir
2. [pull_request_template.md](pull_request_template.md) desta skill

O template do projeto prevalece: preencher as seções que ele tem e, para um conteúdo desta skill que ele não prevê (resumo visual, evidência, criticidade do merge), usar a seção do projeto mais próxima. Cabeçalho (primeiras linhas do template, depois do alerta): use "closes" para features; "fixes" para bugs; substitua `#xyz` pelo número real da issue. Sem issue, remova as duas linhas.

Em seguida, publicar:

1. Se a branch não está no remoto, `git push -u origin HEAD`.
2. Sem PR da branch, `gh pr create --base <target-branch> --title "<título>" --body-file <arquivo>`; com PR, `gh pr edit <n> --body-file <arquivo>`. O título segue a convenção de commits do projeto consumidor, sem atribuição de IA no corpo.
3. Apagar o `pr-<branch-name>.md` depois de publicado.

A mensagem final traz o link do PR e, se houver captura para anexar, o pedido ao dev com o passo a passo.
