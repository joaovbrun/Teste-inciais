from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class Busca:
    programa: str
    origem: str
    destino: str
    regiao: str          # "europa" ou "eua"
    ano: int
    mes: int
    cabine: str          # economy, premium, business, first

    @property
    def chave(self) -> str:
        return f"{self.programa}|{self.origem}|{self.destino}|{self.ano}-{self.mes:02d}|{self.cabine}"


@dataclass(frozen=True)
class Resultado:
    programa: str
    origem: str
    destino: str
    data: date
    cabine: str
    milhas: int
    taxas_brl: float = 0.0
    cia: str = ""             # código da companhia que opera (ex.: LA, AF)
    assentos: int | None = None
    direto: bool = False


@dataclass
class Alerta:
    """Uma rota/programa/cabine com as datas que passaram no filtro."""
    programa: str
    origem: str
    destino: str
    regiao: str
    cabine: str
    cia: str
    direto: bool
    assentos: int | None
    milhas: int                       # menor valor entre as datas
    taxas_brl: float
    preco_brl: float                  # estimativa em R$ (milheiro + taxas)
    milheiro_brl: float
    datas: list[tuple[date, int, float, bool]] = field(default_factory=list)  # (data, milhas, R$, nova?)
    volta: list[tuple[date, int]] = field(default_factory=list)              # (data, milhas) no sentido inverso
