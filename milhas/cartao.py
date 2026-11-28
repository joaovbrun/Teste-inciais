"""Gera a imagem do alerta (HTML -> PNG com o Chromium do Playwright)."""
from __future__ import annotations

import html
import os
from pathlib import Path

from .aeroportos import CABINES, MESES_CURTOS, cidade, nome_programa
from .modelos import Alerta

CORES = {
    "qatar_avios": "#5C0632", "smiles": "#F26722", "latam_pass": "#1B0088",
    "azul": "#0B4EA2", "flying_blue": "#051C6B", "aadvantage": "#0078D2", "demo": "#5C0632",
}


def _m(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def _r(v: float) -> str:
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def html_cartao(a: Alerta) -> str:
    e = html.escape
    d = min((x for x in a.datas if x[3]), key=lambda x: (x[1], x[0]))[0]
    cor = CORES.get(a.programa, "#333")
    voo = "Voo direto" if a.direto else "Com conexão"
    assentos = f'<span>💺 {a.assentos} assentos</span>' if a.assentos else ""
    cia = f'<span>✈ Cia: <b>{e(a.cia)}</b></span>' if a.cia else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Segoe UI,Roboto,Helvetica,Arial,sans-serif;background:#fff;width:680px}}
.top{{background:{cor};color:#fff;display:flex;justify-content:space-between;align-items:center;padding:18px 28px}}
.top b{{font-size:20px}} .top span{{font-size:14px;opacity:.85}}
.sub{{display:flex;justify-content:space-between;align-items:center;padding:18px 28px;border-bottom:1px solid #eee}}
.rota{{font-weight:700;font-size:22px;letter-spacing:1px;color:#222}}
.rota i{{font-style:normal;color:#aaa;margin:0 8px;font-size:16px}}
.cab{{font-size:12px;font-weight:700;color:#3b5bdb;background:#e7edff;border:1px solid #b9c8ff;border-radius:6px;padding:4px 10px;margin-left:12px;letter-spacing:1px}}
.data{{font-size:15px;color:#555}}
.wrap{{background:#f6f6f8;padding:20px 22px 10px}}
.box{{background:#fff;border-radius:14px;border:1px solid #e6e6ea;overflow:hidden}}
.voo{{display:flex;align-items:center;padding:22px 24px}}
.ap{{text-align:center;width:120px}} .ap b{{display:block;font-size:32px;color:#666}} .ap small{{color:#888;font-size:14px}}
.linha{{flex:1;text-align:center;color:#2b8a3e;font-size:13px;position:relative;padding-top:26px}}
.linha:before{{content:"";position:absolute;left:8px;right:8px;top:44px;border-top:2px solid #ddd}}
.linha:after{{content:"✈";position:absolute;left:50%;top:10px;transform:translateX(-50%);color:#3b5bdb;font-size:22px}}
.linha span{{position:relative;top:24px}}
.preco{{border-left:1px solid #eee;padding-left:22px;text-align:right;min-width:150px}}
.preco b{{display:block;font-size:34px;color:{cor}}} .preco small{{color:#777;font-size:14px;display:block}}
.info{{display:flex;gap:28px;padding:12px 24px;background:#fafafa;border-top:1px solid #eee;color:#555;font-size:14px}}
.est{{display:flex;justify-content:space-between;padding:14px 24px;background:#eef9f0;border-top:1px solid #d8f0dd;color:#2b8a3e;font-size:15px}}
.est b{{font-size:19px}}
.rod{{text-align:center;color:#999;font-size:12px;padding:12px 0 16px;background:#f6f6f8}}
</style></head><body>
<div class="top"><b>{e(nome_programa(a.programa))}</b><span>Resultado de busca</span></div>
<div class="sub"><div><span class="rota">{e(a.origem)}<i>→</i>{e(a.destino)}</span><span class="cab">{e(CABINES.get(a.cabine, a.cabine.upper()))}</span></div>
<div class="data">📅 {d.day} {MESES_CURTOS[d.month-1]} {d.year}</div></div>
<div class="wrap"><div class="box">
 <div class="voo">
  <div class="ap"><b>{e(a.origem)}</b><small>{e(cidade(a.origem))}</small></div>
  <div class="linha"><span>{voo}</span></div>
  <div class="ap"><b>{e(a.destino)}</b><small>{e(cidade(a.destino))}</small></div>
  <div class="preco"><b>{_m(a.milhas)}</b><small>milhas</small><small>+ taxas <b style="display:inline;font-size:14px;color:#333">{_r(a.taxas_brl)}</b></small></div>
 </div>
 <div class="info">{cia}{assentos}<span>📆 {len(a.datas)} data(s) disponível(is)</span></div>
 <div class="est"><span>💵 Preço estimado (milheiro {_r(a.milheiro_brl)})</span><b>{_r(a.preco_brl)}</b></div>
</div></div>
<div class="rod">Monitor pessoal de milhas · Monitoramento automático</div>
</body></html>"""


def gerar_png(alertas: list[Alerta], pasta: Path) -> list[Path]:
    """Renderiza um PNG por alerta e devolve os caminhos."""
    from playwright.sync_api import sync_playwright

    pasta.mkdir(parents=True, exist_ok=True)
    caminhos = []
    with sync_playwright() as p:
        exe = os.environ.get("CHROMIUM_PATH")  # opcional: caminho de um Chromium já instalado
        nav = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        pag = nav.new_page(viewport={"width": 680, "height": 400}, device_scale_factor=2)
        for a in alertas:
            pag.set_content(html_cartao(a))
            nome = f"{a.programa}_{a.origem}-{a.destino}_{a.cabine}_{a.datas[0][0]:%Y%m%d}.png"
            destino = pasta / nome
            pag.locator("body").screenshot(path=str(destino))
            caminhos.append(destino)
        nav.close()
    return caminhos
