# Teste de mutação manual

Um teste verde só prova que ele não quebrou com a implementação atual, e não que verifica algo. A
mutação estraga a implementação de propósito e confirma que o teste percebe.

**Como mutar:**
- Trocar operador de comparação (`>=` → `>`, `>` → `>=`, `==` → `!=`)
- Inverter uma condição booleana (`if (!x)` → `if (x)`)
- Remover uma chamada ou linha (um `add`, um `filter`, uma validação)
- Trocar um valor por outro plausível (um default, um limite, uma constante)
- Assertion que nunca falha: texto esperado digitado à mão com caractere parecido (en dash × em dash,
  aspas tipográficas, espaço não separável) ou assertion negativa (`assertFalse`, `isNot`, "não contém")
  sem caso positivo. A assertion negativa só vale se o teste prova que pode falhar: o agente deve mutar o código
  para produzir o valor proibido e ver o teste quebrar.

Aplique e reverta cada mutação com a ferramenta de edição de arquivos; o mutante que não compila é
substituído por outro compilável.

**Ciclo por mutante:** mutar → rodar o teste → confirmar a falha (mutante morto) → reverter → confirmar
que volta ao verde. Nenhuma mutação fica no código entre um teste e o seguinte: se o agente for
interrompido no meio, o código de produção fica quebrado sem ninguém perceber.

**O mutante sobrevivente (quando o teste passa mesmo mutado) geralmente é sinal de teste fraco**, não
de "mutação irrelevante". Antes de descartá-lo, pergunte se a mutação muda comportamento observável
pela interface pública. Se sim, o teste precisa de uma asserção mais específica:
`assertEquals(indiceEsperado, x)` no lugar de `assertTrue(x > -1)`.
