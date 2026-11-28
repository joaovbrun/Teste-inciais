"""Base para coletores que usam o SEU Chrome, no SEU computador.

- Usa o Google Chrome instalado (channel="chrome"), com janela visível.
- Cada programa tem um perfil próprio em milhas/perfil_navegador/<programa>,
  onde fica o seu login (você entra uma vez com `python -m milhas.login <programa>`).
- Não usa disfarce, proxy nem quebra de captcha: se o site pedir captcha ou
  bloquear, o coletor lança CaptchaOuBloqueio e o monitor para e te avisa.
- A forma recomendada de ler os dados é capturar as respostas JSON que o
  próprio site carrega (mais estável que ler o HTML).
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Callable

from .base import CaptchaOuBloqueio, Coletor

PERFIS = Path(__file__).resolve().parent.parent / "perfil_navegador"
SINAIS_BLOQUEIO = re.compile(r"captcha|access denied|acesso negado|are you a robot|não sou um robô", re.I)


def abrir_contexto(programa: str, visivel: bool = True):
    from playwright.sync_api import sync_playwright

    pw = sync_playwright().start()
    ctx = pw.chromium.launch_persistent_context(
        user_data_dir=str(PERFIS / programa), channel="chrome", headless=not visivel,
        locale="pt-BR", viewport={"width": 1280, "height": 900},
    )
    return pw, ctx


class ColetorNavegador(Coletor):
    def abrir(self) -> None:
        self._pw, self.ctx = abrir_contexto(self.programa)
        self.pagina = self.ctx.pages[0] if self.ctx.pages else self.ctx.new_page()

    def fechar(self) -> None:
        try:
            self.ctx.close()
        finally:
            self._pw.stop()

    def checar_bloqueio(self) -> None:
        texto = self.pagina.locator("body").inner_text(timeout=10000)[:5000]
        if SINAIS_BLOQUEIO.search(texto):
            raise CaptchaOuBloqueio(f"{self.programa} pediu captcha/bloqueou")

    def abrir_e_capturar_json(self, url: str, filtro: Callable[[str], bool],
                              espera_ms: int = 20000) -> list[Any]:
        """Abre a URL e devolve os JSONs das respostas cuja URL passa no filtro."""
        capturados: list[Any] = []

        def ao_responder(resp):
            if filtro(resp.url) and "json" in (resp.headers.get("content-type") or ""):
                try:
                    capturados.append(resp.json())
                except (json.JSONDecodeError, Exception):
                    pass

        self.pagina.on("response", ao_responder)
        try:
            self.pagina.goto(url, wait_until="domcontentloaded", timeout=60000)
            self.pagina.wait_for_timeout(espera_ms)
            self.checar_bloqueio()
        finally:
            self.pagina.remove_listener("response", ao_responder)
        return capturados
