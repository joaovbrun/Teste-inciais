"""Envio dos alertas pelo seu robô do Telegram.

O token e o chat ficam em variáveis de ambiente (nunca no código):
  TELEGRAM_BOT_TOKEN  -> dado pelo @BotFather
  TELEGRAM_CHAT_ID    -> o seu chat (veja o README)
"""
from __future__ import annotations

import os
from pathlib import Path

import requests

API = "https://api.telegram.org/bot{token}/{metodo}"
LIMITE_LEGENDA = 1024


def _cred() -> tuple[str, str]:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat:
        raise RuntimeError("Defina TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID (veja o README).")
    return token, chat


def enviar_texto(texto: str) -> None:
    token, chat = _cred()
    r = requests.post(API.format(token=token, metodo="sendMessage"),
                      data={"chat_id": chat, "text": texto, "disable_web_page_preview": True},
                      timeout=30)
    r.raise_for_status()


def enviar_alerta(imagem: Path, legenda: str) -> None:
    token, chat = _cred()
    curta = legenda if len(legenda) <= LIMITE_LEGENDA else ""
    with open(imagem, "rb") as f:
        r = requests.post(API.format(token=token, metodo="sendPhoto"),
                          data={"chat_id": chat, "caption": curta},
                          files={"photo": f}, timeout=60)
    r.raise_for_status()
    if not curta:
        enviar_texto(legenda)
