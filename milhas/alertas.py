"""Decide o que vira alerta e monta o texto no formato do Telegram."""
from __future__ import annotations

from datetime import date

from .aeroportos import MESES, bandeira, cidade, tag_programa
from .historico import Historico
from .modelos import Alerta, Busca


def preco_brl(milhas: int, taxas: float, milheiro: float) -> float:
    return milhas / 1000 * milheiro + taxas


def montar_alerta(busca: Busca, novas: set[date], hist: Historico, cfg: dict,
                  hoje: date | None = None) -> Alerta | None:
    """Gera um alerta se houver pelo menos uma data NOVA abaixo do limite."""
    hoje = hoje or date.today()
    limite = cfg["limite_milhas"].get(busca.regiao, {}).get(busca.cabine)
    if limite is None:
        return None
    milheiro = float(cfg["milheiro_brl"].get(busca.programa, 0))

    todas = [r for r in hist.disponiveis(busca.programa, busca.origem, busca.destino,
                                         busca.cabine, hoje) if r.milhas <= limite]
    if not any(r.data in novas for r in todas):
        return None

    # o cartão mostra a data nova mais barata
    destaque = min((r for r in todas if r.data in novas), key=lambda r: (r.milhas, r.data))

    volta = [(r.data, r.milhas) for r in hist.disponiveis(
        busca.programa, busca.destino, busca.origem, busca.cabine, hoje) if r.milhas <= limite]

    return Alerta(
        programa=busca.programa, origem=busca.origem, destino=busca.destino,
        regiao=busca.regiao, cabine=busca.cabine, cia=destaque.cia, direto=destaque.direto,
        assentos=destaque.assentos, milhas=destaque.milhas, taxas_brl=destaque.taxas_brl,
        preco_brl=preco_brl(destaque.milhas, destaque.taxas_brl, milheiro), milheiro_brl=milheiro,
        datas=[(r.data, r.milhas, preco_brl(r.milhas, r.taxas_brl, milheiro), r.data in novas)
               for r in todas],
        volta=volta,
    )


def _milhas(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def _reais(v: float) -> str:
    return f"R$ {v:,.0f}".replace(",", ".")


def _linha_data(d: date) -> str:
    return f"{d.day} #{MESES[d.month - 1]} {d.year % 100:02d}"


def texto(alerta: Alerta, max_datas: int = 15) -> str:
    """Legenda no estilo dos canais: origem, destino, cia, programa, datas (NEW)."""
    a = alerta
    linhas = [
        f"✈️ Origem #{a.origem} {cidade(a.origem)}",
        f"Destino #{a.destino} {cidade(a.destino)} {bandeira(a.destino)}",
        *([f"Cia #{a.cia}"] if a.cia else []),
        f"Programa #{tag_programa(a.programa)}",
        f"Cabine #{a.cabine}",
        "",
        "Datas disponíveis:",
    ]
    datas = sorted(a.datas, key=lambda x: (not x[3], x[0]))[:max_datas]  # novas primeiro
    for d, milhas, brl, nova in datas:
        selo = "🆕 " if nova else "      "
        linhas.append(f"{selo}{_linha_data(d)}  {_milhas(milhas)} ({_reais(brl)})")
    if len(a.datas) > max_datas:
        linhas.append(f"… e mais {len(a.datas) - max_datas} datas")
    if a.volta:
        linhas += ["", f"🔁 Volta #{a.destino} → #{a.origem} a partir de {_milhas(min(m for _, m in a.volta))}:",
                   ", ".join(_linha_data(d) for d, _ in a.volta[:12])]
    return "\n".join(linhas)
