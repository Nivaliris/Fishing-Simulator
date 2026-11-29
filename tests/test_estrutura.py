# Conjunto — teste inicial de importação dos módulos, sem testar regras do jogo.
import importlib

import pytest


@pytest.mark.parametrize(
    "modulo",
    [
        "models.peixe",
        "models.jogador",
        "services.pesca",
        "minijogos.minijogo",
        "minijogos.sequencia",
        "minijogos.precisao",
        "minijogos.calculo_rapido",
        "main",
        "demo",
    ],
)
def test_importacao(modulo: str) -> None:
    assert importlib.import_module(modulo).__name__ == modulo
