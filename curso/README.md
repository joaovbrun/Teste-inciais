# Método Elite · Curso para concursos de alto rendimento

Curso montado para um engenheiro (Controle e Automação + Segurança do Trabalho) que parte do zero e tem cerca de **14 horas por semana** (1h30 por dia útil e 3h30 por dia no fim de semana).

**Alvos, em ordem:** Câmara/Senado → Receita Federal e CGU → ICMS GO/DF → TCE-GO/TCM-GO/TCDF → TCU → Perito PF → Banco Central → AFT → BNDES.

## 🎯 Missão Receita 2027 (ativa até 21/03/2027)

O edital da Receita Federal saiu em 18/12/2026. Até a prova, o estudo segue o plano de **13 semanas para Analista-Tributário** (banca FGV, prova em 21/03/2027). O cronograma da Fase 1 fica em pausa, e as aulas de Português, Constitucional, Administrativo e Lógica da Fase 1 fazem parte do plano da Missão.

| Arquivo | Conteúdo |
|---|---|
| [receita-2027/00-raio-x-do-edital.md](receita-2027/00-raio-x-do-edital.md) | Regras da prova, pontos por disciplina, mínimos, metas e por que Analista |
| [receita-2027/01-plano-13-semanas.md](receita-2027/01-plano-13-semanas.md) | O plano dia a dia, de 21/12 a 21/03, com videoaulas escolhidas nas semanas 1 e 2 |
| [receita-2027/02-edital-verticalizado.md](receita-2027/02-edital-verticalizado.md) | Os 178 itens do conteúdo programático, com a semana em que cada um é estudado |
| [receita-2027/03-discursivas.md](receita-2027/03-discursivas.md) | Como a FGV corrige + 6 temas de discursiva com espelho |

Na plataforma, tudo isso fica na aba **Missão Receita**: contagem regressiva, tarefas da semana, edital verticalizado com marcação T/Q e metas.

## Duas formas de estudar (formato C)

1. **Plataforma interativa:** painel da semana, checklist de tarefas, aulas, videoaulas por tópico e simulados com correção automática, nota no padrão Cebraspe e histórico. O progresso fica salvo na sua conta.
2. **Documentos em texto** (esta pasta): os mesmos conteúdos em Markdown, para ler no GitHub, imprimir ou exportar.

## Mapa dos arquivos

| Arquivo | Conteúdo |
|---|---|
| [00-concursos-alvo.md](00-concursos-alvo.md) | Seus concursos, salários, bancas e **matriz de matérias por concurso** |
| [01-cronograma-geral.md](01-cronograma-geral.md) | As 4 fases, semana padrão, método de estudo, metas e modo pós-edital |
| [02-fase1-semana-a-semana.md](02-fase1-semana-a-semana.md) | As 16 semanas da Fase 1, com tópicos, aulas e links de videoaulas |
| [03-videoaulas-e-materiais.md](03-videoaulas-e-materiais.md) | Canais, cursos oficiais gratuitos (ENAP, Senado, TCU), lei seca e bancos de questões |
| [teoria/](teoria/) | Aulas teóricas (por enquanto, semanas 1 e 2 das 4 matérias) |
| [simulados/](simulados/) | Simulados com gabarito comentado |
| [plataforma/index.html](plataforma/index.html) | A plataforma interativa (gerada) |

## Radar de editais

A aba **Radar de editais** da plataforma mostra a situação de cada concurso-alvo: inscrições abertas, edital publicado, autorizado/previsto, realizado ou sem previsão. Para cada um, traz datas, o que fazer e as fontes.

Uma tarefa agendada roda **todos os dias às 18h45 (horário de Brasília)**: pesquisa novidades, atualiza o radar e envia uma **notificação no celular** quando há algo relevante. Os dados do radar ficam no banco da plataforma, e não neste repositório.

## O que já está liberado

- ✅ Cronograma completo das 4 fases + Fase 1 detalhada semana a semana (16 semanas)
- ✅ Aulas das **semanas 1 e 2**: PT-01, PT-02, DC-01, DC-02, DA-01, DA-02, RL-01, RL-02
- ✅ **Simulado 01** (32 questões, semanas 1 e 2)
- ⏳ Próximas entregas: aulas das semanas 3 e 4 + Simulado 02, e assim por diante a cada duas semanas

## Para quem mantém o curso

As fontes editáveis são `dados/fase1.json`, `dados/receita2027.json`, `teoria/*.md`, `simulados/*.json`, os documentos `0*.md` e `receita-2027/00-*.md` e `03-*.md`. O arquivo `dados/receita2027-edital.json` foi extraído do Anexo I do edital por `ferramentas/parse_edital_receita.py`. Depois de editar, rode:

```bash
pip install markdown
python3 curso/build.py
```

O script gera `02-fase1-semana-a-semana.md`, `simulados/<id>.md`, `receita-2027/01-*.md`, `receita-2027/02-*.md` e `plataforma/index.html`.
