"""Coletores: um por programa de milhas.

Cada coletor recebe uma Busca (origem, destino, mês, cabine) e devolve uma
lista de Resultado. Registre novos coletores em COLETORES.
"""
import os

from .demo import ColetorDemo, ColetorDemoMudou

COLETORES = {
    "demo": ColetorDemoMudou if os.environ.get("DEMO_MUDOU") else ColetorDemo,
}
