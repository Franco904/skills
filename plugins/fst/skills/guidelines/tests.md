# Testes

Teste verifica **comportamento** pela interface pública: o código muda por inteiro, o teste não. Esta
base vale para todo teste; as seções "Unitário", "Integração" e "Apresentação" valem só para o nível
que nomeiam.

## Todos os níveis

### Descrição e idioma

- A descrição deve usar o termo de negócio, na língua do negócio, e seguir o template
  "Deve [resultado] quando [ação], dado que [contexto opcional]".
- A descrição não deve citar tipo, estado interno, valor de enum, método nem colaborador da
  implementação. O critério de aceitação da especificação, quando existe, dá o texto.
- A descrição diz *o quê* o sistema faz, nunca *como*: "Deve rejeitar Estadia quando o período
  conflita com outra ocupação", em vez de "Deve retornar o erro de sobreposição".

### Organização

- A classe de teste deve ser uma por arquivo, com o nome do arquivo de produção mais o sufixo de teste,
  no mesmo pacote dele.
- Cada teste deve rodar numa instância nova: mocks e SUT nascem a cada caso, sem estado compartilhado.
- As declarações devem seguir esta ordem: dependências mockadas, SUT, constantes, preparação e
  encerramento, testes agrupados por método público e, por último, auxiliares privados. Quem abre o
  arquivo lê primeiro o contrato.
- Quando a montagem do SUT varia entre os testes, a função de montagem deve receber o que varia.
- A construção de objeto de teste reutilizada em mais de um teste deve virar builder compartilhado.
  Antes de criar um, o dev deve procurar o que já existe.

### Valores de entrada

- O valor de entrada deve ser aleatório sempre que o teste não depende do valor específico, para não
  acoplar a valor fixo. O dado com semântica (nome, endereço, identificador) deve vir de um gerador
  de dados falsos.
- A fonte de aleatoriedade deve morar só no utilitário compartilhado de teste.

### Teste ligado

- O teste não deve suprimir aviso, nem ser desligado ou pulado (`ignore`, `disabled`, condição de
  ambiente). O teste que falha deve ser corrigido ou removido.

### Bons e maus testes

- **Bom:** verifica comportamento que o chamador percebe, usa só a API pública do SUT e sobrevive a
  refatoração interna.
- **Mau:** mocka colaborador interno da mesma camada, testa método privado, usa reflection, quebra
  quando a refatoração não muda comportamento, e verifica contagem ou ordem de chamada sem valor de
  negócio (a contagem exata vale; "pelo menos" e "no máximo" não).
- A verificação deve passar pela interface que o SUT expõe: ler o estado por um atalho (acesso cru à
  persistência) contorna o que o chamador enxerga.
- A **asserção negativa** (ausência de texto, de item, de evento) só vale se o teste prova que pode
  falhar: o texto esperado deve vir do recurso que a produção usa, nunca digitado à mão, e o teste
  deve ser mutado.

### Mock

- O mock deve ficar só na **fronteira do sistema**: serviço externo, armazenamento, sistema de arquivos,
  tempo e aleatoriedade. Para quem consome, o caso de uso e o repositório também são fronteira.
- O colaborador interno da mesma camada, e tudo que o módulo controla por inteiro, deve ser real.
- O tipo mockado deve ser dependência recebida pelo construtor (ou parâmetro da função testada): o
  mock que exige instrumentar chamada estática ou construtor indica chamada de plataforma fora da
  fronteira. A chamada deve ir para a borda, ou a dependência deve ser substituível por injeção.
- A injeção de dependência e a interface pequena e específica por operação tornam a fronteira fácil de
  mockar (ver `interface-design`).

## Unitário

Valida a lógica das menores unidades, isolada de infraestrutura e do sistema operacional.

- Cada método público do SUT deve ter **um grupo** próprio, e o grupo deve ter ao menos um teste. Um
  grupo englobando a classe inteira não deve existir.
- Cada teste deve cobrir **um caminho** do fluxo do método ("todos os caminhos"). O caso de borda
  improvável e sem valor de negócio não deve ter teste.
- O teste de **domínio** (agregado, Value Object, serviço de domínio) deve usar objetos puros, sem
  framework, mock nem camada de fora do domínio.
- O teste de **caso de uso** e de **apresentação** deve mockar todas as dependências de fronteira e
  nunca tocar persistência real.
- O teste de **infraestrutura** deve mockar a dependência externa. O que depende de persistência real
  ou de transação pertence ao teste de integração.
- O caminho de falha deve verificar o **tipo e o valor do erro** devolvido, não só que houve erro.
- A regra de domínio tem teste próprio e isolado. O caso de uso orquestra essa regra, e o teste dele
  deve verificar a orquestração, sem repetir a regra.
- **Leitura** deve verificar os parâmetros passados à fonte de dados e o mapeamento do resultado, e
  nunca operação de escrita. **Escrita** deve verificar as operações de escrita chamadas, os argumentos
  depois de construído o agregado e os erros dos caminhos de falha.

## Integração

Valida o ponto onde o código do projeto encontra tecnologia fora do controle dele: persistência,
criptografia, serialização, sistema operacional. O teste verifica o comportamento do app nesse ponto,
não a biblioteca.

- O teste de integração deve existir só quando o comportamento depende da tecnologia real e um mock
  não o reproduz. Onde o teste unitário basta, ele deve ser preferido: é mais rápido.
- A cobertura deve ser **funcional**: o estado resultante da operação é válido perante a tecnologia.
  Os caminhos lógicos internos ficam com o teste unitário, e os casos de integração devem ser menos
  numerosos.
- O **fake** simples e funcional deve isolar a dependência que não está sob teste. O mock só entra
  para verificar uma chamada, e a necessidade frequente disso aponta SUT com mais de uma
  responsabilidade.
- Cada caso deve rodar com **ambiente novo e isolado** (banco em memória criado no início e fechado
  no fim). O estado não deve passar de um caso para outro.
- **Caixa cinza:** o cenário (arrange) deve ser montado pela API da própria tecnologia; o efeito
  (assert) deve ser lido pela consulta do próprio SUT. A leitura crua da tecnologia só vale quando o
  SUT não expõe consulta equivalente.
- A consulta sem ordenação explícita não garante ordem: o teste não deve usar acesso posicional e
  deve comparar sem ordem (conjunto).

## Apresentação

Valida a orquestração de estado da tela (estados emitidos, eventos, chamadas às dependências) e o
mapeamento do domínio para o modelo de UI, sem renderizar interface.

- O **estado** deve ser verificado por leitura pontual ou pela sequência de emissões; o **evento**
  de uso único, pelo coletor do próprio teste. Coletor lançado fora do controle do teste não deve
  existir.
- O teste deve verificar a delegação às dependências, os argumentos com regra de negócio e, quando a
  dependência falha, o estado de erro correspondente.
- O mapeamento do domínio para o modelo de UI (campos, formatação, campo condicional, ordem) deve ter
  teste próprio, com objetos puros e sem mock.
- O teste não deve verificar renderização (cor, visibilidade, layout) nem repetir regra de negócio já
  coberta no domínio e no caso de uso. Renderização pertence ao teste de UI.
