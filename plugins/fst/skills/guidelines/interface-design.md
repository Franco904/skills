# Design de interfaces

De "A Philosophy of Software Design" (Ousterhout):

Projete **módulos profundos**: encapsule bastante comportamento por trás de uma interface pequena e
posicionada em um ponto de injeção claro. O comportamento complexo deve ser testável através dessa
interface. Use os princípios descritos sempre que o código estiver sendo projetado ou reestruturado. O
objetivo é elevar: capacidade por unidade para os chamadores, concentração de mudanças para os
mantenedores e testabilidade para ambos.

> "Interface" aqui não é a palavra-chave da linguagem: é a superfície de contato, que inclui todos os
> fatos que um chamador precisa saber para usar o módulo sem olhar a implementação: assinatura dos
> métodos públicos, efeitos colaterais, erros possíveis e garantias (ex: "esse método é idempotente",
> "essa chamada é thread-safe").

## Deep Modules x Shallow Modules

**Módulo profundo** = interface pequena + muita implementação. **Módulo raso** = interface grande +
pouca implementação, que só repassa (evitar).

Ao projetar interfaces, pergunte:

- Posso reduzir o número de métodos?
- Posso simplificar os parâmetros?
- Posso esconder mais complexidade internamente?

## Princípios

- **Profundidade é uma propriedade da interface, não da implementação**: um módulo profundo pode ser
  internamente composto de partes pequenas (métodos privados, classes auxiliares) e dependências
  mockáveis e intercambiáveis — elas não fazem parte da interface e não a tornam grande. O que importa
  é o que o chamador enxerga.
- **Teste da exclusão**: imagine excluir o módulo. Se a complexidade desaparecer, era um
  pass-through: só repassava a chamada adiante, sem esconder nada nem agregar valor — ex: um caso de
  uso raso entre a apresentação e o acesso a dados. Se a complexidade reaparece em N chamadores, ele
  era útil e deve ser preservado.
- **A interface é a superfície para testes**: chamadores em código de produção e testes usam o mesmo
  ponto de injeção. Precisar testar *além* dela (métodos privados, reflection) indica módulo mal
  projetado. O teste usa a interface do módulo, com dependências reais ou substitutas inteiras, e não
  usa mock parcial nem visibilidade ampliada só para ele.
- **YAGNI**: a abstração entra quando algo realmente varia através dela pelo ponto de injeção, porque
  indireção tem custo. Espere o segundo caso de uso real antes de generalizar: "porque pode precisar no
  futuro" não é caso de uso.
- **Pass-through variable**: parâmetro (de construtor ou de método) que uma classe só recebe para
  repassar a outra, sem usá-lo, é vazamento de interface. A dependência é entregue direto ao consumidor
  final no ponto de composição, e o dado é lido por quem precisa, não carregado pelas camadas de cima.
- **Estado compartilhado mora numa instância** criada no ponto de composição, e o estado mutável fica
  fora de variável global ou estática.

### Desenhando para testabilidade

Boas interfaces tornam os testes naturais:

1. **Aceite dependências, não as crie**: o construtor recebe a dependência em vez de instanciá-la.
2. **Retorne resultados, não produza efeitos colaterais**: a função que devolve o total calculado é
   mais testável que a que altera a entidade recebida.
3. **Superfície pequena e específica por responsabilidade**: menos métodos e parâmetros pedem menos
   testes e menos configuração. Prefira várias interfaces pequenas a uma "gorda", para que
   implementadores, mocks e stubs não precisem satisfazer contratos que não fazem sentido para eles
   (complexidade acidental). Equilibre com o valor de negócio.
