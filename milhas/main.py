"""Monitor pessoal de milhas.

Uso (na pasta do repositório):
  python -m milhas.main               # execução normal (envia no Telegram)
  python -m milhas.main --seco        # não envia: salva os cartões em milhas/saida/
  python -m milhas.main --demo --seco # testa tudo com dados de exemplo
"""
from __future__ import annotations

import argparse
import random
import time
from datetime import date
from pathlib import Path

import yaml

from . import alertas as al
from . import telegram
from .cartao import gerar_png
from .coletores import COLETORES
from .coletores.base import CaptchaOuBloqueio
from .historico import Historico
from .modelos import Busca

PASTA = Path(__file__).resolve().parent


def meses(n: int, hoje: date) -> list[tuple[int, int]]:
    out, a, m = [], hoje.year, hoje.month
    for _ in range(n + 1):
        out.append((a, m))
        m += 1
        if m > 12:
            a, m = a + 1, 1
    return out


def montar_fila(cfg: dict, programas: list[str], hoje: date) -> list[Busca]:
    """Todas as buscas possíveis (ida e volta), em ordem estável para o rodízio."""
    fila = []
    for prog in programas:
        for a, m in meses(cfg["meses_a_frente"], hoje):
            for regiao, destinos in cfg["destinos"].items():
                for dest in destinos:
                    for orig in cfg["origens"]:
                        for cab in cfg["cabines"]:
                            fila.append(Busca(prog, orig, dest, regiao, a, m, cab))
                            fila.append(Busca(prog, dest, orig, regiao, a, m, cab))  # volta
    return fila


def teste_telegram(cfg: dict, hoje: date, seco: bool) -> None:
    """Gera um alerta de exemplo (dados falsos) e envia, para testar o robô."""
    from datetime import timedelta

    from .modelos import Alerta
    d = [hoje + timedelta(days=n) for n in (262, 264, 320, 271)]
    milheiro = float(cfg["milheiro_brl"].get("qatar_avios", 62))
    a = Alerta("qatar_avios", "GRU", "GVA", "europa", "economy", "LA", True, 9, 31000, 0.0,
               31 * milheiro, milheiro,
               datas=[(x, 31000, 31 * milheiro, i < 3) for i, x in enumerate(d)],
               volta=[(hoje + timedelta(days=n), 31000) for n in (270, 275, 276)])
    img = gerar_png([a], PASTA / "saida")[0]
    legenda = "🧪 TESTE (dados de exemplo)\n\n" + al.texto(a)
    if seco:
        print(legenda, "\n", img)
    else:
        telegram.enviar_alerta(img, legenda)
        print("Alerta de teste enviado. Confira o Telegram.")


def main() -> None:
    ap = argparse.ArgumentParser(description="Monitor pessoal de milhas")
    ap.add_argument("--seco", action="store_true", help="não envia no Telegram; salva os cartões em saida/")
    ap.add_argument("--demo", action="store_true", help="usa dados de exemplo (sem acessar sites)")
    ap.add_argument("--buscas", type=int, help="quantas buscas nesta execução (padrão: config)")
    ap.add_argument("--teste-telegram", action="store_true", help="envia um alerta de exemplo e sai")
    ap.add_argument("--config", default=str(PASTA / "config.yaml"))
    args = ap.parse_args()

    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    hoje = date.today()
    if args.teste_telegram:
        return teste_telegram(cfg, hoje, args.seco)
    programas = ["demo"] if args.demo else cfg["programas"]
    hist = Historico(PASTA / "dados" / ("demo.sqlite" if args.demo else "historico.sqlite"))

    fila = montar_fila(cfg, programas, hoje)
    n = args.buscas or cfg["buscas_por_execucao"]
    ini = hist.cursor() % len(fila)
    lote = (fila + fila)[ini:ini + min(n, len(fila))]
    print(f"Fila: {len(fila)} buscas no total; nesta execução: {len(lote)} (a partir da {ini + 1}).")

    coletores = {p: COLETORES[p]() for p in programas}
    for c in coletores.values():
        c.abrir()

    novas_por_rota: dict[tuple, tuple[Busca, set]] = {}
    feitas = 0
    try:
        for i, busca in enumerate(lote):
            if i and not args.demo:
                time.sleep(random.uniform(*cfg["pausa_entre_buscas_seg"]))
            resultados = coletores[busca.programa].buscar(busca)
            primeira_vez = not hist.ja_buscada(busca.chave)
            novas = hist.registrar(busca, resultados)
            feitas += 1
            print(f"  {busca.origem}->{busca.destino} {busca.mes:02d}/{busca.ano} {busca.cabine}: "
                  f"{len(resultados)} resultado(s), {len(novas)} nova(s)"
                  + (" [1a vez: só registra]" if primeira_vez else ""))
            if novas and not primeira_vez:
                rota = (busca.programa, busca.origem, busca.destino, busca.cabine)
                novas_por_rota.setdefault(rota, (busca, set()))[1].update(novas)
    except CaptchaOuBloqueio as e:
        msg = f"⚠️ Monitor de milhas pausado: {e}. Abra o site, resolva e rode de novo."
        print(msg)
        if not args.seco:
            telegram.enviar_texto(msg)
    finally:
        for c in coletores.values():
            c.fechar()
        hist.salvar_cursor(ini + feitas)

    gerados = [a for b, novas in novas_por_rota.values()
               if (a := al.montar_alerta(b, novas, hist, cfg, hoje))]
    gerados.sort(key=lambda a: a.milhas)  # mais baratos primeiro
    gerados = gerados[:cfg.get("max_alertas_por_execucao", 10)]
    if not gerados:
        print("Nenhum alerta novo.")
        return

    imagens = gerar_png(gerados, PASTA / "saida")
    for alerta, img in zip(gerados, imagens):
        legenda = al.texto(alerta)
        if args.seco:
            img.with_suffix(".txt").write_text(legenda, encoding="utf-8")
            print(f"[seco] {img}")
        else:
            telegram.enviar_alerta(img, legenda)
    print(f"{len(gerados)} alerta(s) {'gerado(s)' if args.seco else 'enviado(s)'}.")


if __name__ == "__main__":
    main()
