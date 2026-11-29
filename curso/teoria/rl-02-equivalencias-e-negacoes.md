# Aula RL-02 · Equivalências lógicas e negação de proposições

**Semana 2 · Raciocínio Lógico** · Tempo estimado: 1h de teoria + 1h de exercícios

> **Pré-requisito:** a aula RL-01 (tabela-verdade). Este é o assunto de lógica **mais cobrado** pelas bancas FGV, Cebraspe e FCC.

---

## 1. O que são proposições equivalentes

Duas proposições são **equivalentes** (≡) quando têm **a mesma tabela-verdade**: o mesmo valor em todas as linhas. Na prática, dizem a mesma coisa com outras palavras.

---

## 2. As equivalências da condicional (decore estas três)

| Proposição | Equivalente | Nome |
|---|---|---|
| P → Q | **~Q → ~P** | **Contrapositiva** ("inverte e nega") |
| P → Q | **~P ∨ Q** | **Condicional em disjunção** ("nega o primeiro, troca por OU") |
| P ↔ Q | **(P → Q) ∧ (Q → P)** | **Bicondicional em duas condicionais** |

**Exemplo:** "Se estudo, então sou aprovado."
- ≡ "Se **não** sou aprovado, então **não** estudo." (contrapositiva)
- ≡ "**Não** estudo **ou** sou aprovado." (disjunção)

### Cuidado com as **falsas** equivalências

| Proposição | "Parece" equivalente, mas **não é** | Nome |
|---|---|---|
| P → Q | Q → P | **Recíproca** |
| P → Q | ~P → ~Q | **Inversa** |

> <mark>Pegadinha nº 1 de lógica em concursos:</mark> "Se estudo, sou aprovado" **NÃO** equivale a "Se não estudo, não sou aprovado". Alguém pode ser aprovado sem estudar, por sorte, e a primeira frase continua verdadeira.

---

## 3. Leis de De Morgan (negação de E e de OU)

| Proposição | Negação | Regra prática |
|---|---|---|
| P **∧** Q | **~P ∨ ~Q** | Nega as duas partes e troca **E** por **OU** |
| P **∨** Q | **~P ∧ ~Q** | Nega as duas partes e troca **OU** por **E** |

**Exemplos:**
- "Pedro é engenheiro **e** Maria é auditora."
  Negação: "Pedro **não** é engenheiro **ou** Maria **não** é auditora."
- "Vou à praia **ou** ao cinema."
  Negação: "**Não** vou à praia **e não** vou ao cinema."

> Para quem é de automação: é exatamente o teorema de De Morgan da álgebra booleana, NOT(A AND B) = NOT A OR NOT B.

---

## 4. Negação da condicional e da bicondicional

| Proposição | Negação | Regra prática |
|---|---|---|
| P → Q | **P ∧ ~Q** | "**Mantém** o primeiro, **E**, **nega** o segundo" (macete **MA-NÉ**) |
| P ↔ Q | **P ⊻ Q** (ou… ou) | Também vale: P ↔ ~Q ou ~P ↔ Q |
| P ⊻ Q | **P ↔ Q** | — |

**Exemplo:** "Se chove, então a rua fica molhada."
Negação: "Chove **e** a rua **não** fica molhada."

> <mark>Erro comum:</mark> a negação de uma condicional **não é outra condicional**. "Se chove, a rua não fica molhada" **não** é a negação. A negação correta sempre usa **E**.

**Por que funciona?** A condicional só é falsa na linha V → F. Negá-la é afirmar que estamos nessa linha: P verdadeiro **e** Q falso.

---

## 5. Prévia: negação de "todo", "algum" e "nenhum"

Este assunto será aprofundado na semana 15, mas já cai junto com equivalências:

| Proposição | Negação |
|---|---|
| **Todo** A é B | **Algum** A **não** é B |
| **Algum** A é B | **Nenhum** A é B |
| **Nenhum** A é B | **Algum** A é B |

> "Todos os servidores são pontuais" → negação: "**Algum** servidor **não** é pontual". **Não** é "Nenhum servidor é pontual".

---

## 6. Exemplos comentados

**1. (Cebraspe)** A proposição "Se o contribuinte declarou, então não será multado" é equivalente a "Se o contribuinte foi multado, então não declarou".
→ **CERTO.** Contrapositiva: P → ~Q ≡ Q → ~P (inverte e nega: ~(~Q) → ~P).

**2. (FGV)** A negação de "Ana é auditora ou Bruno é perito" é:
(A) Ana não é auditora ou Bruno não é perito.
(B) Ana não é auditora e Bruno não é perito. ✔
(C) Ana é auditora e Bruno é perito.
(D) Se Ana é auditora, Bruno não é perito.
(E) Ana não é auditora e Bruno é perito.
→ **B.** De Morgan: nega as duas partes e troca OU por E.

**3. (Cebraspe)** A negação de "Se o edital sair, então eu estudarei mais" é "O edital sai e eu não estudarei mais".
→ **CERTO.** Macete MA-NÉ.

**4. (FCC)** Uma proposição equivalente a "Se Carlos é aprovado, então ele comemora" é:
(A) Se Carlos comemora, então ele é aprovado.
(B) Se Carlos não é aprovado, então ele não comemora.
(C) Carlos não é aprovado ou comemora. ✔
(D) Carlos é aprovado e não comemora.
(E) Carlos é aprovado ou não comemora.
→ **C.** P → Q ≡ ~P ∨ Q. A letra (A) é a recíproca, a (B) é a inversa e a (D) é a **negação**.

---

## Tabela de bolso (cole na parede)

| Original | Equivalente | Negação |
|---|---|---|
| P ∧ Q | Q ∧ P | ~P ∨ ~Q |
| P ∨ Q | Q ∨ P · ~P → Q | ~P ∧ ~Q |
| P → Q | ~Q → ~P · ~P ∨ Q | P ∧ ~Q |
| P ↔ Q | (P → Q) ∧ (Q → P) | P ⊻ Q |
| Todo A é B | — | Algum A não é B |

## Resumo para revisão (24h · 7 dias · 30 dias)

- [ ] Contrapositiva: P → Q ≡ ~Q → ~P.
- [ ] P → Q ≡ ~P ∨ Q.
- [ ] Recíproca e inversa **não** são equivalentes.
- [ ] De Morgan: nega as partes e troca E por OU (e vice-versa).
- [ ] Negação da condicional: P ∧ ~Q (MA-NÉ).
- [ ] Negação de "todo" é "algum… não".

**Próximo passo:** faça 25 exercícios de equivalências e negações. É o tópico que mais rende pontos em lógica.
