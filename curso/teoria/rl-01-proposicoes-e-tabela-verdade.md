# Aula RL-01 · Proposições, conectivos e tabela-verdade

**Semana 1 · Raciocínio Lógico** · Tempo estimado: 1h de teoria + 1h de exercícios

> **Para você, engenheiro:** isto é **álgebra booleana** com outro nome. V = 1, F = 0, conjunção = AND, disjunção = OR, negação = NOT. A diferença está na **linguagem**: a banca escreve tudo em português, e é na tradução das frases que mora a dificuldade.

---

## 1. O que é uma proposição

**Proposição** é uma **oração declarativa** que pode ser classificada como **verdadeira (V) ou falsa (F)**, mas nunca as duas coisas ao mesmo tempo.

| É proposição? | Exemplo | Por quê |
|---|---|---|
| ✔ Sim | "Brasília é a capital do Brasil." | Declarativa, com valor V |
| ✔ Sim | "2 + 2 = 5." | Declarativa, com valor F (ser falsa não impede) |
| ✘ Não | "Que horas são?" | **Interrogativa** |
| ✘ Não | "Estude todos os dias!" | **Imperativa** (ordem) |
| ✘ Não | "Que prova difícil!" | **Exclamativa** |
| ✘ Não | "x + 3 = 10." | **Sentença aberta**: o valor depende de x |
| ✘ Não | "Ele é auditor." | Sentença aberta: quem é "ele"? |
| ✘ Não | "Esta frase é falsa." | **Paradoxo**: não pode ser V nem F |

**Princípios da lógica clássica:**
1. **Identidade:** uma proposição verdadeira é verdadeira.
2. **Não contradição:** nenhuma proposição é V e F ao mesmo tempo.
3. **Terceiro excluído:** toda proposição é V ou F, sem terceira opção.

---

## 2. Conectivos lógicos

| Conectivo | Símbolo | Leitura | É **V** quando… | É **F** quando… |
|---|---|---|---|---|
| Negação | ~P ou ¬P | "não P" | P é F | P é V |
| Conjunção | P ∧ Q | "P **e** Q" | **as duas** são V | pelo menos uma é F |
| Disjunção inclusiva | P ∨ Q | "P **ou** Q" | pelo menos uma é V | **as duas** são F |
| Disjunção exclusiva | P ⊻ Q | "**ou** P **ou** Q" | **exatamente uma** é V | as duas têm o mesmo valor |
| Condicional | P → Q | "**se** P, **então** Q" | em todos os outros casos | **P é V e Q é F** (só isso) |
| Bicondicional | P ↔ Q | "P **se e somente se** Q" | as duas têm o **mesmo** valor | os valores são diferentes |

### Tabela-verdade completa

| P | Q | P ∧ Q | P ∨ Q | P ⊻ Q | P → Q | P ↔ Q |
|---|---|---|---|---|---|---|
| V | V | V | V | F | V | V |
| V | F | F | V | V | **F** | F |
| F | V | F | V | V | V | F |
| F | F | F | F | F | V | V |

> <mark>A regra mais importante do tema:</mark> a condicional **só é falsa** na linha **"Vera Fischer" (V → F)**. Se o antecedente é falso, a condicional é **verdadeira**, não importa o consequente.

**Número de linhas da tabela-verdade:** **2ⁿ**, sendo n o número de proposições simples. Com 3 proposições são 8 linhas; com 4, são 16.

---

## 3. Formas de escrever a condicional (cai muito)

Todas as frases abaixo equivalem a **P → Q**:

- Se P, então Q.
- Se P, Q.
- Q, se P.
- Quando P, Q.
- P implica Q.
- **P é condição suficiente para Q.**
- **Q é condição necessária para P.**
- P somente se Q.
- Todo P é Q.

> **Macete "SUfiNEcessária":** na condicional, o antecedente é **SU**ficiente e o consequente é **NE**cessário. Exemplo: "Ser aprovado é condição **necessária** para tomar posse" equivale a "Se tomo posse, então fui aprovado".

---

## 4. Tautologia, contradição e contingência

| Classificação | Resultado na última coluna da tabela | Exemplo |
|---|---|---|
| **Tautologia** | **Sempre V** | P ∨ ~P ("Chove ou não chove") |
| **Contradição** | **Sempre F** | P ∧ ~P ("Chove e não chove") |
| **Contingência** | Às vezes V, às vezes F | P → Q |

---

## 5. Exemplos comentados (estilo Cebraspe)

**1.** Considere P: "O auditor é aprovado" e Q: "O auditor toma posse". Se P é F e Q é V, a proposição P → Q é falsa.
→ **ERRADO.** Com antecedente F, a condicional é V.

**2.** A proposição "Se 3 > 5, então o Sol é frio" é verdadeira.
→ **CERTO.** O antecedente (3 > 5) é falso, então a condicional é verdadeira.

**3.** A frase "Estude lógica todos os dias" é uma proposição simples.
→ **ERRADO.** É uma frase imperativa e não pode receber valor V ou F.

**4.** A tabela-verdade da proposição (P ∧ Q) → (R ∨ S) tem 16 linhas.
→ **CERTO.** Há 4 proposições simples, e 2⁴ = 16.

**5.** "Ou João é engenheiro, ou João é auditor" é falsa se João for engenheiro e auditor.
→ **CERTO.** É disjunção exclusiva ("ou… ou"), falsa quando as duas partes são verdadeiras.

---

## Resumo para revisão (24h · 7 dias · 30 dias)

- [ ] Proposição é declarativa e tem valor V ou F. Perguntas, ordens, exclamações, sentenças abertas e paradoxos não são proposições.
- [ ] **E**: V só se as duas forem V. **OU**: F só se as duas forem F.
- [ ] **Ou… ou**: V se exatamente uma for V.
- [ ] **Se… então**: F **só** em V → F.
- [ ] **Se e somente se**: V quando os valores são iguais.
- [ ] Antecedente = condição suficiente; consequente = condição necessária.
- [ ] Número de linhas da tabela = 2ⁿ.

**Próximo passo:** faça 20 exercícios de tabela-verdade e de classificação de proposições.
