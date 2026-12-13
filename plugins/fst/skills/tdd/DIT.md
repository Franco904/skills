# Design It Twice

De "A Philosophy of Software Design" (Ousterhout): a primeira ideia dificilmente é a melhor. Para o
módulo candidato de design não-trivial (novo ponto de injeção, dependência cross-seam, módulo novo),
explore interfaces alternativas com subagentes em paralelo.

1. **Escopo do problema.** Antes de despachar os subagentes, escreva ao dev: as restrições que
   qualquer nova interface precisa satisfazer, as dependências dela e um sketch de código aproximado
   que dê concretude às restrições (não é uma sugestão). Em seguida, siga direto para o passo 2: o
   dev lê enquanto os subagentes trabalham.
2. **Subagentes.** Despache 3+ em paralelo, cada um produzindo uma interface **radicalmente
   diferente** sob uma restrição distinta:
    - minimizar a interface: 1–3 entry points, com a máxima alavanca por entry point;
    - maximizar a flexibilidade: muitos casos de uso e extensões;
    - otimizar o chamador mais comum: o caso default fica trivial;
    - (se aplicável) favorecer inversão de dependências nas dependências cross-seam.

   O prompt de cada um leva um resumo técnico próprio (caminhos de arquivo, acoplamento, natureza da
   dependência — local substituível × remoto externo —, o que fica atrás do ponto de injeção) e o
   vocabulário do `GLOSSARY.md`. A saída de cada um: a interface (tipos, métodos, parâmetros, caminhos
   de erro e invariantes), um exemplo de uso, o que a implementação esconde, a natureza da dependência
   com os adapters e os trade-offs (onde a alavanca é alta e onde é baixa).
3. **Comparação.** Apresente os designs em sequência e compare-os em prosa por **profundidade**,
   **localidade** (onde as mudanças se concentram) e **facilidade de uso** pelo chamador. Termine com
   a opção recomendada e o porquê, ou um híbrido se elementos de designs diferentes combinarem: o dev
   quer uma leitura forte, não um menu.
