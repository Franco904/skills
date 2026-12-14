# Issues no GitHub

Usado por `to-epic`, `to-issues` e `wayfinder` para publicar e ligar issues. Os comandos usam `gh api`, que preenche `{owner}` e `{repo}` com o repositório atual.

## Tipos

| Tipo          | O que é                                                                 | Pai              |
|---------------|-------------------------------------------------------------------------|------------------|
| **Épico**     | O problema, a solução e o escopo                                        | nenhum           |
| **História**  | Fatia vertical do ponto de vista do especialista de domínio             | Épico            |
| **Tarefa**    | Ação pontual ou necessidade técnica                                     | Épico            |
| **Atividade** | Fatia vertical menor de uma história ou tarefa complexa (opcional)      | História, Tarefa |

O tipo vai no campo **Type** da issue. Consulte os disponíveis uma vez por sessão:

```bash
gh api graphql -F owner='{owner}' -F name='{repo}' -f query='
  query($owner: String!, $name: String!) {
    repository(owner: $owner, name: $name) { issueTypes(first: 25) { nodes { name } } }
  }' -q '.data.repository.issueTypes.nodes[].name'
```

Compare ignorando o prefixo numérico (`2 - Épico` corresponde a Épico) e use o nome exato que a consulta devolveu. Se o tipo não existir no repositório, use um label com o nome dele (`Épico`, `História`...), criando-o se faltar.

## Label `Discovery`

- **Sem Type**: uma decisão a tomar, resolvida pelo `wayfinder`.
- **Com Type**: uma entrega que ainda precisa de discovery. Só vai para o `/fst:tdd` depois que o label sair.

Crie o label se ele faltar no repositório.

## Comandos

Criar, guardando o `id` e o `number` da resposta:

```bash
gh api repos/{owner}/{repo}/issues -f title='<título>' -F body=@<arquivo> -f type='<tipo>' -q '{id, number, html_url}'
```

Para usar label, troque `-f type='<tipo>'` por `-f 'labels[]=<label>'`.

Ligar ao pai (**Parent issue**) e registrar bloqueio (**Blocked by**). A URL leva o `number`; o campo leva o `id`:

```bash
gh api repos/{owner}/{repo}/issues/<number do pai>/sub_issues -F sub_issue_id=<id da filha>
gh api repos/{owner}/{repo}/issues/<number da bloqueada>/dependencies/blocked_by -F issue_id=<id da bloqueadora>
```

Conferir o pai (responde 404 se não houver) e os bloqueios:

```bash
gh api repos/{owner}/{repo}/issues/<number>/parent -q .number
gh api repos/{owner}/{repo}/issues/<number>/dependencies/blocked_by -q '.[].number'
```
