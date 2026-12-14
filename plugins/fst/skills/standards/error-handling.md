# Tratamento de erros

De "A Philosophy of Software Design" (Ousterhout), capítulo "Define errors out of existence": cada lugar
que precisa tratar um erro é complexidade que vaza para a interface e se multiplica pelos chamadores. O
objetivo é **reduzir o número de lugares onde erros precisam ser tratados**, para **todo** erro:
exceção genuína ou caminho infeliz. Um resultado cujo lado de erro poderia não existir também obriga N
chamadores a tratá-lo.

## A escada

Aplique em ordem, e desça para o próximo passo só quando o atual não couber.

### 1. Definir fora da existência

Redefina a semântica da operação para que o caso deixe de ser erro: some o gatilho e some o tratamento
em todos os chamadores. A exclusão idempotente garante "o registro não existe" ao final, tenha existido
antes ou não, e só a falha de infraestrutura volta como erro (passo 3).

> **Critério:** redefina só se o estado final estiver correto do ponto de vista de **todos** os
> chamadores. A redefinição que depende de adivinhar a intenção ("o chamador provavelmente quis X")
> esconde bug do chamador: desça para o próximo passo.

O tipo que absorve a entrada inválida é a mesma ideia no domínio.

### 2. Mascarar

O módulo detecta e trata a falha em nível baixo, sem expô-la ao chamador. É legítimo apenas quando os
três itens valem:

- **(a) Promessa da interface cumprida:** o chamador recebe exatamente o que a interface prometeu, por
  retry, fallback para cache válido, recomputação ou valor padrão previsto.
- **(b) Falha observável:** o log de exceções ou a telemetria a registra, mesmo sem aparecer na
  assinatura.
- **(c) Degradação declarada:** o comentário de **interface** (convenção de documentação da linguagem)
  diz quando e para quê o resultado degrada. O comentário de implementação não conta, porque o chamador
  não o enxerga. Ex.: "Foto cujo download falha é substituída pelo placeholder local, sem interromper
  as demais; cada falha vai para a telemetria".

Sem algum dos três, é **engolir o erro**: o chamador acredita que a operação foi cumprida. Os sinais
são o valor de fallback aplicado em silêncio ao resultado, o tratador de erro que só devolve um valor e
a captura que só registra log, sem degradação declarada. O dado que vem de sistema externo com campo
obrigatório ausente é descartado ou degradado no limite, o que também exige (b) e (c).

### 3. Agregar

Quando o erro precisa chegar a alguém, trate muitos pontos de falha em **um único lugar**. A propagação
dentro do app e na fronteira com o mundo externo é um tipo de retorno de erro (sucesso ou erro), porque
o `try-catch-finally` em excesso pesa no desempenho e quebra a linearidade do código. O chamador de
alto nível é o agregador: uma única ramificação sobre o resultado decide o que fazer.

- **A exceção nasce e morre dentro da mesma camada.** A biblioteca de terceiros lança, e **um único
  tratador de borda** na camada de acesso ao mundo externo captura, registra e converte em retorno de
  erro; nenhuma exceção cruza para a lógica de negócio, a aplicação ou a apresentação.
- **O protocolo da borda existe uma vez só:** relançar as falhas fatais do passo 4 (e o cancelamento,
  quando a linguagem tem cancelamento cooperativo),
  registrar no log de exceções e converter. Só o tratador de borda captura a exceção genérica; fora
  dele, capture o subtipo específico da biblioteca ou use um wrapper dele. O acesso a dados não tem
  tratamento próprio.
- **O wrapper escolhe o degrau:** agregar devolve um erro genérico de infraestrutura; mascarar registra
  e devolve o valor de fallback, com a degradação declarada na interface (passo 2). O wrapper novo
  delega ao protocolo, e não o copia.
- **O log de depuração só roda em build de debug**, e o código de produção não imprime direto no
  console.
- **O log de exceções** registra mensagem e causa técnica no ponto da captura, só na camada de acesso
  ao mundo externo. A falha esperada retornada como erro não precisa de log; a falha mascarada precisa
  (passo 2).

#### Princípio: não distinga o que nenhum chamador distingue

Cada tipo de erro é parte da interface. A hierarquia (`Timeout`, `NoInternet`, `InvalidPayload`) cujo
único chamador trata todos os casos igual é granularidade sem consumidor: colapse-a. Vale para a
hierarquia de exceções dentro da camada e para o lado de erro do retorno (ver "Modelando o lado de erro
do retorno").

#### Princípio: exceções apenas para o que é excepcional

De "O Programador Pragmático" (Hunt & Thomas), o **teste da exclusão** detecta a exceção usada como
fluxo de controle: imagine excluir o **tratador** (`try`/`catch`).

- Se o código continua completando a tarefa principal no caminho normal, o tratador era rede de
  segurança para falha externa ou inesperada: uso correto.
- Se remover o tratador impede a tarefa **no fluxo normal** (decidir um resultado de negócio, quebrar
  um laço, desviar fluxo), ele era lógica de controle disfarçada: volte ao passo 1 ou modele como
  retorno de erro.

### 4. Deixar crashar

Quando não há recuperação significativa, não trate.

> **Critério:** crashar é obrigatório quando continuar pode **produzir ou propagar estado
> corrompido**. Perder a operação em andamento é preferível a persistir ou sincronizar dado errado.

- **O crash deliberado fica na camada de acesso ao mundo externo.** Fora dela, o nulo é tratado e o
  estado inválido é impedido pelo tipo (passo 1) ou recusado pela factory como erro de domínio.
- **O bloco do wrapper de borda** contém **apenas** a conversa com o mundo externo e o mapeamento
  mecânico do que voltou. A lógica de domínio (validação, cálculo, decisão) dentro dele teria os bugs
  convertidos em erro genérico e escondidos do monitoramento de estabilidade.
- **A asserção sobre o dado que acabou de voltar do mundo externo** pode ficar dentro do bloco quando o
  crash não resolveria (reiniciar o processo não corrige o dado nem o ambiente): o wrapper a converte
  em erro (passo 3). Quando o crash resolve (memória esgotada), nada o captura e o processo cai.

**Nunca capture o que sinaliza estado irrecuperável do processo ou do ambiente:**

- **Falha do runtime** (memória esgotada, estouro de pilha) não é a exceção comum: nenhuma captura
  genérica deve alcançá-la, inclusive a do wrapper de borda.
- **Permissão negada pelo sistema operacional:** a permissão é verificada antes da chamada (passo 1), e
  se ainda assim falha, o bug está no fluxo de verificação.
- **Falha de criptografia** (autenticação do dado inválida ao decifrar): dado adulterado ou chave
  errada, e continuar é operar sobre dado não confiável. A exceção é a invalidação de chave prevista
  pela plataforma (troca do bloqueio de tela): trate pela escada, recriando a chave e exigindo novo
  login.

Permissão e criptografia podem ser subtipos da exceção comum, que a captura do wrapper alcançaria. O
wrapper as relança, e quem embrulha a exceção de biblioteca preserva o tipo original para a checagem
funcionar.

## Modelando o lado de erro do retorno

O resultado tem um só tipo de erro fechado: quem precisa distinguir ramifica sobre o valor, e a
ramificação é exaustiva, **sem caso padrão**, para o compilador avisar quando surgir caso novo. A UI
trata todo erro de infraestrutura igual. Escolha a forma do erro pela necessidade do chamador:

| Forma              | Quando usar                                                                                   |
|--------------------|-----------------------------------------------------------------------------------------------|
| Enumeração         | Caso padrão: não carrega dado associado                                                       |
| Classe com dado    | O erro carrega dado estruturado associado a ele                                               |
| Hierarquia fechada | O chamador precisa ramificar por subtipo para decidir o fluxo (ex: abortar tudo × só um item) |

Nenhuma forma carrega mensagem nem causa técnica: elas vão para o log de exceções (passo 3). A
ramificação sobre o valor do erro é o uso correto; a ramificação sobre o objeto da exceção ou sobre o
bloco `catch` não é.
