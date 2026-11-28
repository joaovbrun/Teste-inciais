"""Histórico em SQLite: o que já foi visto (para o selo NEW) e o rodízio da fila."""
from __future__ import annotations

import sqlite3
from datetime import date, datetime
from pathlib import Path

from .modelos import Busca, Resultado

ESQUEMA = """
CREATE TABLE IF NOT EXISTS vistos (
    programa TEXT, origem TEXT, destino TEXT, data TEXT, cabine TEXT,
    milhas INTEGER, taxas_brl REAL, cia TEXT, assentos INTEGER, direto INTEGER,
    primeiro_visto TEXT, ultimo_visto TEXT,
    PRIMARY KEY (programa, origem, destino, data, cabine)
);
CREATE TABLE IF NOT EXISTS estado (chave TEXT PRIMARY KEY, valor TEXT);
"""


class Historico:
    def __init__(self, caminho: Path) -> None:
        caminho.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(caminho)
        self.db.executescript(ESQUEMA)

    # ---------- rodízio da fila ----------
    def cursor(self) -> int:
        row = self.db.execute("SELECT valor FROM estado WHERE chave='cursor'").fetchone()
        return int(row[0]) if row else 0

    def salvar_cursor(self, valor: int) -> None:
        self.db.execute("INSERT OR REPLACE INTO estado VALUES ('cursor', ?)", (str(valor),))
        self.db.commit()

    def ja_buscada(self, chave: str) -> bool:
        """Marca a busca como feita e diz se ela já tinha sido feita antes."""
        k = "buscada|" + chave
        antes = self.db.execute("SELECT 1 FROM estado WHERE chave=?", (k,)).fetchone() is not None
        if not antes:
            self.db.execute("INSERT INTO estado VALUES (?, '1')", (k,))
            self.db.commit()
        return antes

    # ---------- resultados ----------
    def registrar(self, busca: Busca, resultados: list[Resultado]) -> set[date]:
        """Grava os resultados do mês buscado e devolve as datas NOVAS
        (nunca vistas, que tinham sumido e voltaram, ou que ficaram mais baratas)."""
        agora = datetime.now().isoformat(timespec="seconds")
        prefixo = f"{busca.ano}-{busca.mes:02d}-%"
        chave = (busca.programa, busca.origem, busca.destino, busca.cabine)

        anteriores = {
            r[0]: r[1] for r in self.db.execute(
                "SELECT data, milhas FROM vistos WHERE programa=? AND origem=? AND destino=? "
                "AND cabine=? AND data LIKE ?", (*chave, prefixo))
        }

        # menor valor por data
        melhores: dict[date, Resultado] = {}
        for r in resultados:
            if r.data not in melhores or r.milhas < melhores[r.data].milhas:
                melhores[r.data] = r

        novas: set[date] = set()
        for d, r in melhores.items():
            antes = anteriores.get(d.isoformat())
            if antes is None or r.milhas < antes:
                novas.add(d)
            self.db.execute(
                "INSERT INTO vistos VALUES (?,?,?,?,?,?,?,?,?,?,?,?) "
                "ON CONFLICT(programa, origem, destino, data, cabine) DO UPDATE SET "
                "milhas=excluded.milhas, taxas_brl=excluded.taxas_brl, cia=excluded.cia, "
                "assentos=excluded.assentos, direto=excluded.direto, ultimo_visto=excluded.ultimo_visto",
                (*chave[:3], d.isoformat(), busca.cabine, r.milhas, r.taxas_brl, r.cia,
                 r.assentos, int(r.direto), agora, agora))

        # datas que sumiram: apaga, para virarem NEW se voltarem
        sumiram = set(anteriores) - {d.isoformat() for d in melhores}
        for d in sumiram:
            self.db.execute(
                "DELETE FROM vistos WHERE programa=? AND origem=? AND destino=? AND cabine=? AND data=?",
                (*chave, d))
        self.db.commit()
        return novas

    def disponiveis(self, programa: str, origem: str, destino: str, cabine: str,
                    a_partir_de: date) -> list[Resultado]:
        rows = self.db.execute(
            "SELECT data, milhas, taxas_brl, cia, assentos, direto FROM vistos "
            "WHERE programa=? AND origem=? AND destino=? AND cabine=? AND data>=? ORDER BY data",
            (programa, origem, destino, cabine, a_partir_de.isoformat()))
        return [Resultado(programa, origem, destino, date.fromisoformat(r[0]), cabine,
                          r[1], r[2], r[3], r[4], bool(r[5])) for r in rows]
