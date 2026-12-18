"""Gera curso/dados/receita2027-edital.json a partir do texto do Anexo I do Edital nº 1/2026 RFB (AFRFB e ATRFB).

Uso: pdftotext -layout edital.pdf edital.txt  (depois recorte o Anexo I em anexo1.txt)
     python3 curso/ferramentas/parse_edital_receita.py anexo1.txt curso/dados/receita2027-edital.json
"""
import json
import re
import sys
from pathlib import Path

src = Path(sys.argv[1]).read_text(encoding="utf-8")
out = Path(sys.argv[2])

partes = src.split("CONTEÚDO PROGRAMÁTICO - ANALISTA-TRIBUTÁRIO")
assert len(partes) == 2


def limpar(t):
    t = t.split("ANEXO II")[0]
    t = t.replace("MÓDULO II – CONHECIMENTOS ESPECÍFICOS", " ").replace("MÓDULO I – CONHECIMENTOS BÁSICOS", " ")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(?<=[a-zà-ú])- (?=[a-zà-úA-Z])", "-", t)
    for a, b in [("infraçõesà", "infrações à"), ("concursoserá", "concurso será")]:
        t = t.replace(a, b)
    return t


CARGOS = {
    "afrfb": (limpar(partes[0]), [
        ("lp", "Língua Portuguesa", "basicos", 10),
        ("li", "Língua Inglesa", "basicos", 6),
        ("rlm", "Raciocínio Lógico-Matemático e Estatística", "basicos", 6),
        ("dcon", "Direito Constitucional", "basicos", 8),
        ("dadm", "Direito Administrativo", "basicos", 8),
        ("eco", "Economia e Finanças Públicas", "basicos", 6),
        ("agp", "Administração Geral e Pública", "basicos", 6),
        ("fd", "Fluência em Dados", "basicos", 10),
        ("cont", "Contabilidade Geral e Avançada", "especificos", 12),
        ("aud", "Auditoria", "especificos", 10),
        ("dt", "Direito Tributário", "especificos", 12),
        ("dp", "Direito Previdenciário", "especificos", 10),
        ("lt", "Legislação Tributária", "especificos", 12),
        ("ci", "Comércio Internacional", "especificos", 12),
        ("la", "Legislação Aduaneira", "especificos", 12),
    ]),
    "atrfb": (limpar(partes[1]), [
        ("lp", "Língua Portuguesa", "basicos", 10),
        ("li", "Língua Inglesa", "basicos", 8),
        ("rlm", "Raciocínio Lógico-Matemático e Estatística", "basicos", 8),
        ("dcon", "Direito Constitucional", "basicos", 8),
        ("dadm", "Direito Administrativo", "basicos", 8),
        ("agp", "Administração Geral e Pública e Finanças Públicas", "basicos", 8),
        ("fd", "Fluência em Dados", "basicos", 10),
        ("cont", "Contabilidade Geral", "especificos", 16),
        ("dt", "Direito Tributário e Previdenciário", "especificos", 20),
        ("lt", "Legislação Tributária", "especificos", 22),
        ("la", "Legislação Aduaneira", "especificos", 22),
    ]),
}


def cortar(corpo, padrao_num, inicio=1):
    """Posições dos itens numerados em sequência (padrao_num recebe o número esperado)."""
    cortes, n = [], inicio
    while True:
        m = re.search(padrao_num(n), corpo[cortes[-1][1] if cortes else 0:])
        if not m:
            break
        base = cortes[-1][1] if cortes else 0
        cortes.append((base + m.start(), base + m.end(), n))
        n += 1
    return cortes


def fatiar(corpo, cortes):
    for j, (s, e, num) in enumerate(cortes):
        fim = cortes[j + 1][0] if j + 1 < len(cortes) else len(corpo)
        yield num, corpo[e:fim].strip()


def titulo_e_resto(bruto, prefixo):
    sub = re.search(rf"(?:(?<=\s)|^){re.escape(prefixo)}1\.\s", bruto)
    titulo = (bruto[: sub.start()] if sub else bruto).strip().rstrip(" .:")
    return titulo + ".", (bruto[sub.start():].strip() if sub else "")


def disciplina(texto, did, nome, prox_nome):
    m = re.search(re.escape(nome) + r"[:.] (?=1\. )", texto)
    assert m, nome
    ini = m.end()
    if prox_nome:
        mf = re.compile(re.escape(prox_nome) + r"[:.] (?=1\. )").search(texto, ini)
        fim = mf.start()
    else:
        fim = len(texto)
    corpo = texto[ini:fim].strip()
    obs = ""
    if "Observação:" in corpo:
        corpo, obs = corpo.split("Observação:", 1)
    topo = cortar(corpo, lambda n: rf"(?:(?<=\s)|^){n}\.\s")
    poucos = len(topo) < 6
    itens = []
    for num, bruto in fatiar(corpo, topo):
        titulo, resto = titulo_e_resto(bruto, f"{num}.")
        subs = cortar(resto, lambda m, num=num: rf"(?:(?<=\s)|^){num}\.{m}\.\s") if resto else []
        if subs and (poucos or len(resto) > 700) and len(subs) >= 2:
            for m, sbruto in fatiar(resto, subs):
                st, sresto = titulo_e_resto(sbruto, f"{num}.{m}.")
                itens.append({"id": f"{did}-{num}-{m}", "n": f"{num}.{m}", "grupo": titulo, "titulo": st, "detalhe": sresto})
        else:
            itens.append({"id": f"{did}-{num}", "n": str(num), "grupo": "", "titulo": titulo, "detalhe": resto})
    return itens, obs.strip()


saida = {
    "fonte": "Edital nº 1/2026 – RFB, de 18/12/2026, Anexo I",
    "url": "https://conhecimento.fgv.br/sites/default/files/concursos/rfb_concuro_edital_2026_minuta_rev_mw_17_12_26-1-1_0.pdf",
    "cargos": {},
}
for cargo, (texto, lista) in CARGOS.items():
    discs = []
    for k, (did, nome, modulo, q) in enumerate(lista):
        prox = lista[k + 1][1] if k + 1 < len(lista) else None
        itens, obs = disciplina(texto, did, nome, prox)
        discs.append({"id": did, "nome": nome, "modulo": modulo, "questoes": q, "observacao": obs, "itens": itens})
        print(f"{cargo} {did:5} {len(itens):3} itens  q={q}")
    assert sum(d["questoes"] for d in discs if d["modulo"] == "basicos") == 60
    assert sum(d["questoes"] for d in discs if d["modulo"] == "especificos") == 80
    saida["cargos"][cargo] = discs

out.write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
