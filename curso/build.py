#!/usr/bin/env python3
"""Gera os documentos derivados e a plataforma interativa do curso.

Fontes (editáveis à mão):
  curso/dados/fase1.json        cronograma semana a semana da Fase 1
  curso/teoria/*.md             aulas teóricas
  curso/simulados/*.json        simulados (questões, gabarito e comentários)
  curso/0*.md                   documentos gerais

Saídas (geradas, não editar à mão):
  curso/02-fase1-semana-a-semana.md
  curso/simulados/<id>.md
  curso/plataforma/index.html

Uso: python3 curso/build.py   (requer: pip install markdown)
"""
import datetime
import json
import re
from pathlib import Path
from urllib.parse import quote_plus

import markdown

RAIZ = Path(__file__).resolve().parent
LETRAS = "ABCDE"
TAREFAS_DIA = {
    "pt": "Segunda + sábado",
    "dc": "Terça + sábado",
    "da": "Quarta + sábado",
    "rl": "Quinta + domingo",
}


VIDEO = "https://www.youtube.com/watch?v="


def youtube(busca: str) -> str:
    return "https://www.youtube.com/results?search_query=" + quote_plus(busca)


def md_para_html(texto: str) -> str:
    html = markdown.markdown(texto, extensions=["tables", "sane_lists"])
    html = html.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    html = re.sub(r"<li>\[ \]\s*", '<li class="todo">', html)
    html = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', html)
    return html


def titulo_md(texto: str) -> str:
    m = re.search(r"^#\s+(.+)$", texto, re.M)
    return m.group(1).strip() if m else ""


def sem_titulo(texto: str) -> str:
    return re.sub(r"^#\s+.+\n", "", texto, count=1)


def carregar_aulas():
    aulas = {}
    for arq in sorted((RAIZ / "teoria").glob("*.md")):
        texto = arq.read_text(encoding="utf-8")
        aula_id = "-".join(arq.stem.split("-")[:2])
        titulo = titulo_md(texto)
        aulas[aula_id] = {
            "id": aula_id,
            "materia": aula_id.split("-")[0],
            "titulo": titulo.split("·", 1)[-1].strip(),
            "arquivo": f"teoria/{arq.name}",
            "html": md_para_html(sem_titulo(texto)),
        }
    return aulas


def gerar_md_fase1(fase1, aulas, simulados):
    linhas = [
        "# Fase 1 · Fundamentos: semana a semana",
        "",
        "> Arquivo gerado por `build.py` a partir de `dados/fase1.json`. Edite o JSON, não este arquivo.",
        "",
        "Cada semana tem 4 matérias. Para cada uma: **teoria** (aula do curso e/ou videoaula) e **questões**. "
        "Toda sexta-feira é dia de revisão e todo domingo, de bloco de questões ou simulado.",
        "",
        "**Videoaulas:** em cada tópico já liberado, os vídeos foram escolhidos pelo curso. Assista primeiro à **aula principal**; "
        "o vídeo de **questões** é para depois de ler a aula do curso. Os demais são opcionais (reforço, resumo, lei seca). "
        f"Vídeos conferidos em {datetime.date.fromisoformat(fase1.get('videos_verificados_em', '2026-11-29')).strftime('%d/%m/%Y')}.",
        "",
        "| Matéria | Dias | Horas/semana |",
        "|---|---|---|",
    ]
    for mid, m in fase1["materias"].items():
        linhas.append(f"| {m['nome']} | {TAREFAS_DIA[mid]} | {str(m['horas']).replace('.', ',')}h |")
    linhas.append("")
    for s in fase1["semanas"]:
        linhas += [f"## Semana {s['n']}", "", "| Matéria | Tópico | Aula do curso | Videoaulas |", "|---|---|---|---|"]
        for mid, m in fase1["materias"].items():
            t = s[mid]
            aula = aulas.get(t.get("aula") or "")
            aula_txt = f"[{aula['id'].upper()}]({aula['arquivo']})" if aula else "em breve"
            if t.get("videos"):
                vids = "<br>".join(f"**{v['tipo']}:** [{v['titulo']}]({VIDEO + v['id']}) ({v['canal']})" for v in t["videos"])
                vids += f"<br>[mais opções]({youtube(t['busca'])})"
            else:
                vids = f"curadoria em breve · [buscar no YouTube]({youtube(t['busca'])})"
            linhas.append(f"| {m['curto']} | {t['topico']} | {aula_txt} | {vids} |")
        linhas.append("")
        linhas.append("- [ ] Revisão de sexta: resumos, caderno de erros e revisões de 7 e 30 dias")
        if s.get("simulado"):
            sim = simulados.get(s["simulado"])
            alvo = f"[{sim['titulo']}](simulados/{sim['id']}.md)" if sim else f"Simulado {s['simulado'][-2:]} (em breve)"
            linhas.append(f"- [ ] Domingo: **{alvo}** + correção no caderno de erros")
        else:
            linhas.append("- [ ] Domingo: bloco de 30 questões misturando as 4 matérias + correção")
        linhas.append("")
    (RAIZ / "02-fase1-semana-a-semana.md").write_text("\n".join(linhas), encoding="utf-8")


def gerar_md_simulado(sim):
    nomes = {"pt": "Língua Portuguesa", "dc": "Direito Constitucional", "da": "Direito Administrativo", "rl": "Raciocínio Lógico"}
    linhas = [
        f"# {sim['titulo']}",
        "",
        "> Arquivo gerado por `build.py`. Na plataforma interativa, este simulado tem correção automática e histórico de notas.",
        "",
        sim["descricao"],
        "",
        f"**Tempo sugerido:** {sim['tempo_min']} minutos. Nos itens Certo/Errado, cada erro anula um acerto (padrão Cebraspe).",
        "",
    ]
    for tid, t in sim.get("textos", {}).items():
        linhas += [f"### {t['titulo']}", "", "> " + t["corpo"], ""]
    atual = None
    for i, q in enumerate(sim["questoes"], 1):
        if q["materia"] != atual:
            atual = q["materia"]
            linhas += [f"## {nomes[atual]}", ""]
        ref = f" *(com base no {sim['textos'][q['texto']]['titulo']})*" if q.get("texto") else ""
        if q["tipo"] == "ce":
            linhas.append(f"**{i}.**{ref} {q['enunciado']} — ( ) Certo ( ) Errado")
        else:
            linhas.append(f"**{i}.**{ref} {q['enunciado']}")
            linhas.append("")
            for L, alt in zip(LETRAS, q["alternativas"]):
                linhas.append(f"- ({L}) {alt}")
        linhas.append("")
    linhas += ["---", "", "## Gabarito comentado", ""]
    for i, q in enumerate(sim["questoes"], 1):
        g = {"C": "CERTO", "E": "ERRADO"}.get(q["gabarito"], q["gabarito"])
        linhas.append(f"**{i}. {g}.** {q['comentario']}")
        linhas.append("")
    (RAIZ / "simulados" / f"{sim['id']}.md").write_text("\n".join(linhas), encoding="utf-8")


def data_br(iso: str) -> str:
    return datetime.date.fromisoformat(iso).strftime("%d/%m")


def horas_txt(h) -> str:
    h = float(h)
    return (f"{int(h)}h" if h.is_integer() else f"{int(h)}h{int(round((h % 1) * 60)):02d}")


def carregar_receita(fase1):
    """Missão Receita 2027: plano de 13 semanas + edital verticalizado (cargo escolhido)."""
    plano = json.loads((RAIZ / "dados" / "receita2027.json").read_text(encoding="utf-8"))
    edital = json.loads((RAIZ / "dados" / "receita2027-edital.json").read_text(encoding="utf-8"))
    discs = edital["cargos"][plano["cargo"]]
    ids_edital = {i["id"] for d in discs for i in d["itens"]}
    assert [d["id"] for d in discs] == list(plano["materias"]), "matérias do plano e do edital divergem"
    for d in discs:
        assert d["questoes"] == plano["materias"][d["id"]]["q"], d["id"]
    fase1_por_sem = {s["n"]: s for s in fase1["semanas"]}
    cobertura = {}
    for s in plano["semanas"]:
        for k, t in enumerate(s["tarefas"]):
            t["id"] = f"r{s['n']}-{k}"
            assert t["mat"] in plano["materias"] or t["mat"] in plano["extras"], t["mat"]
            for e in t.get("edital", []):
                assert e in ids_edital, f"item do edital inexistente: {e}"
                cobertura.setdefault(e, [])
                if s["n"] not in cobertura[e]:
                    cobertura[e].append(s["n"])
            if t.get("videos_de"):
                n, mid = t.pop("videos_de").split(".")
                t["videos"] = [dict(v) for v in fase1_por_sem[int(n)][mid].get("videos", [])]
            for v in t.get("videos", []):
                v["url"] = VIDEO + v["id"]
    for d in discs:
        for i in d["itens"]:
            i["semanas"] = cobertura.get(i["id"], [])
    return plano, discs, edital


def gerar_md_receita(plano, discs, edital, aulas):
    M = plano["materias"]
    rot = lambda mid: M[mid]["curto"] if mid in M else plano["extras"][mid]
    horas = {}
    for s in plano["semanas"]:
        for t in s["tarefas"]:
            if t["mat"] in M:
                horas[t["mat"]] = horas.get(t["mat"], 0) + t["h"]
    pasta = RAIZ / "receita-2027"
    L = [
        f"# {plano['titulo']} · plano de 13 semanas",
        "",
        "> Arquivo gerado por `build.py` a partir de `dados/receita2027.json`. Edite o JSON, não este arquivo.",
        "",
        f"Prova em **{datetime.date.fromisoformat(plano['prova']).strftime('%d/%m/%Y')}** (data provável). "
        f"Inscrição até **{datetime.date.fromisoformat(plano['inscricao_ate']).strftime('%d/%m/%Y')}**. "
        "Cerca de 14 horas por semana: 1h30 nos dias úteis e 3h30 no sábado e no domingo. "
        "Entenda as regras da prova no [Raio-X do edital](00-raio-x-do-edital.md).",
        "",
        "**Videoaulas:** nas semanas 1 e 2, os vídeos foram escolhidos pelo curso. Assista primeiro à **aula principal**. "
        f"Vídeos conferidos em {datetime.date.fromisoformat(plano['videos_verificados_em']).strftime('%d/%m/%Y')}. "
        "As semanas seguintes recebem curadoria junto com as próximas entregas.",
        "",
        "## Horas de teoria e questões por disciplina",
        "",
        "| Disciplina | Questões na prova | Pontos | Horas no plano |",
        "|---|---|---|---|",
    ]
    for mid, m in M.items():
        pts = m["q"] * (2 if m["modulo"] == "especificos" else 1)
        L.append(f"| {m['nome']} | {m['q']} | {pts} | {horas_txt(horas.get(mid, 0))} |")
    outras = sum(t["h"] for s in plano["semanas"] for t in s["tarefas"] if t["mat"] not in M and s["n"] < 13)
    L += [f"| Questões mistas, 6 discursivas, 2 simulados e revisões | | | {horas_txt(outras)} |", ""]
    for s in plano["semanas"]:
        L += [f"## Semana {s['n']} · {data_br(s['de'])} a {data_br(s['ate'])}", "", f"**Foco:** {s['foco']}", ""]
        if s.get("nota"):
            L += [f"> {s['nota']}", ""]
        L += ["| Dia | Disciplina | Tarefa | Tempo | Videoaulas |", "|---|---|---|---|---|"]
        for t in s["tarefas"]:
            txt = t["txt"]
            if t.get("aula") and t["aula"] in aulas:
                txt += f" · [{t['aula'].upper()}](../{aulas[t['aula']]['arquivo']})"
            if t.get("disc"):
                txt += f" · [tema e espelho](03-discursivas.md)"
            vids = "<br>".join(f"**{v['tipo']}:** [{v['titulo']}]({v['url']}) ({v['canal']})" for v in t.get("videos", [])) or "—"
            L.append(f"| {t['d']} | {rot(t['mat'])} | {txt} | {horas_txt(t['h'])} | {vids} |")
        L.append("")
    (pasta / "01-plano-13-semanas.md").write_text("\n".join(L), encoding="utf-8")

    V = [
        "# Edital verticalizado · Analista-Tributário",
        "",
        "> Arquivo gerado por `build.py` a partir de `dados/receita2027-edital.json`, extraído do "
        f"[Anexo I do edital]({edital['url']}). Na plataforma, cada item tem caixas de **T** (teoria feita) e **Q** (questões feitas).",
        "",
        "A coluna \"semana\" mostra em que semana do plano o item é estudado.",
        "",
    ]
    for d in discs:
        pts = d["questoes"] * (2 if d["modulo"] == "especificos" else 1)
        V += [f"## {d['nome']} · {d['questoes']} questões ({pts} pontos)", ""]
        if d.get("observacao"):
            V += [f"> Observação do edital: {d['observacao']}", ""]
        grupo = None
        for i in d["itens"]:
            if i["grupo"] and i["grupo"] != grupo:
                grupo = i["grupo"]
                V += [f"**{grupo.rstrip('.')}**", ""]
            sem = ", ".join(str(n) for n in i["semanas"]) or "revisão"
            det = f" {i['detalhe']}" if i["detalhe"] else ""
            V.append(f"- [ ] **{i['n']}** {i['titulo']}{det} *(semana {sem})*")
        V.append("")
    (pasta / "02-edital-verticalizado.md").write_text("\n".join(V), encoding="utf-8")


def main():
    fase1 = json.loads((RAIZ / "dados" / "fase1.json").read_text(encoding="utf-8"))
    aulas = carregar_aulas()
    simulados = {}
    for arq in sorted((RAIZ / "simulados").glob("*.json")):
        sim = json.loads(arq.read_text(encoding="utf-8"))
        simulados[sim["id"]] = sim
        gerar_md_simulado(sim)
    gerar_md_fase1(fase1, aulas, simulados)
    plano, discs, edital = carregar_receita(fase1)
    gerar_md_receita(plano, discs, edital, aulas)

    for s in fase1["semanas"]:
        for mid in fase1["materias"]:
            s[mid]["video"] = youtube(s[mid]["busca"])
            for v in s[mid].get("videos", []):
                v["url"] = VIDEO + v["id"]

    docs = {}
    for nome, chave in [("00-concursos-alvo.md", "concursos"), ("01-cronograma-geral.md", "metodo"), ("03-videoaulas-e-materiais.md", "materiais")]:
        texto = (RAIZ / nome).read_text(encoding="utf-8")
        docs[chave] = {"titulo": titulo_md(texto), "html": md_para_html(sem_titulo(texto))}

    for nome, chave in [("receita-2027/00-raio-x-do-edital.md", "raiox"), ("receita-2027/03-discursivas.md", "discursivas")]:
        texto = (RAIZ / nome).read_text(encoding="utf-8")
        texto = re.sub(r"\]\((0\d-[^)]+\.md)\)", lambda m: "](#receita-" + {"02": "edital", "03": "discursivas", "01": "plano", "00": "raiox"}[m.group(1)[:2]] + ")", texto)
        docs[chave] = {"titulo": titulo_md(texto), "html": md_para_html(sem_titulo(texto))}

    dados = {
        "materias": fase1["materias"],
        "semanas": fase1["semanas"],
        "aulas": list(aulas.values()),
        "simulados": list(simulados.values()),
        "docs": docs,
        "receita": {k: plano[k] for k in ("titulo", "cargo", "prova", "inicio", "inscricao_ate", "materias", "extras", "semanas")}
                   | {"edital": discs, "edital_url": edital["url"]},
    }
    blob = json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")
    modelo = (RAIZ / "plataforma" / "modelo.html").read_text(encoding="utf-8")
    saida = modelo.replace("/*__DADOS__*/null", blob)
    (RAIZ / "plataforma" / "index.html").write_text(saida, encoding="utf-8")
    print(f"ok: {len(aulas)} aulas, {len(simulados)} simulado(s), {len(fase1['semanas'])} semanas -> plataforma/index.html")


if __name__ == "__main__":
    main()
