"""Coletor de demonstração: gera resultados falsos, mas estáveis, para testar
o cartão, o histórico (selo NEW) e o Telegram sem acessar nenhum site."""
from __future__ import annotations

import calendar
import random
from datetime import date

from ..modelos import Busca, Resultado
from .base import Coletor


class ColetorDemo(Coletor):
    programa = "demo"

    def __init__(self, semente_extra: str = "") -> None:
        self.semente_extra = semente_extra

    def buscar(self, busca: Busca) -> list[Resultado]:
        rnd = random.Random(busca.chave + self.semente_extra)
        dias = calendar.monthrange(busca.ano, busca.mes)[1]
        base = 31000 if busca.regiao == "europa" else 22000
        cia = rnd.choice(["LA", "AF", "IB", "TP", "AA"])
        out = []
        for d in sorted(rnd.sample(range(1, dias + 1), k=rnd.randint(0, 5))):
            milhas = base + rnd.choice([0, 0, 0, 7500, 15000, 30000])
            out.append(Resultado(
                programa=busca.programa, origem=busca.origem, destino=busca.destino,
                data=date(busca.ano, busca.mes, d), cabine=busca.cabine,
                milhas=milhas, taxas_brl=rnd.choice([0.0, 0.0, 180.0]),
                cia=cia, assentos=rnd.randint(1, 9), direto=rnd.random() < 0.4,
            ))
        return out


class ColetorDemoMudou(ColetorDemo):
    """Igual ao demo, mas com outra semente: simula o site mudando (datas novas)."""

    def __init__(self) -> None:
        super().__init__(semente_extra="-mudou")
