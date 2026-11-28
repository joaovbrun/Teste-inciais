from __future__ import annotations

from abc import ABC, abstractmethod

from ..modelos import Busca, Resultado


class CaptchaOuBloqueio(Exception):
    """O site pediu captcha ou bloqueou. O monitor para e avisa você."""


class Coletor(ABC):
    programa: str = ""

    def abrir(self) -> None:
        """Prepara o navegador/sessão (chamado uma vez por execução)."""

    def fechar(self) -> None:
        """Libera recursos (chamado no fim da execução)."""

    @abstractmethod
    def buscar(self, busca: Busca) -> list[Resultado]:
        """Devolve a disponibilidade em milhas para a busca (mês inteiro)."""
