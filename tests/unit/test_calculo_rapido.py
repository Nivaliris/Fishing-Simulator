"""Parte B — testes das operações e das respostas inválidas."""

from unittest.mock import patch

import pytest

from minijogos.calculo_rapido import CalculoRapido
from minijogos.minijogo import Minijogo


@pytest.mark.parametrize(
    "operador,resposta,tempo,score",
    [
        ("+", "10", 2, 100),
        ("+", "10", 5, 70),
        ("-", "-4", 9, 40),
        ("-", "-4", 11, 0),
        ("+", "9", 1, 0),
        ("+", "abc", 1, 0),
        ("+", "", 1, 0),
        ("+", "10.0", 1, 0),
    ],
)
def test_jogar(operador: str, resposta: str, tempo: float, score: int):
    with (
        patch("minijogos.calculo_rapido.random.randint", side_effect=[3, 7]),
        patch("minijogos.calculo_rapido.random.choice", return_value=operador),
        patch("minijogos.calculo_rapido.time.monotonic", side_effect=[0, tempo]),
        patch("builtins.input", return_value=resposta),
    ):
        assert CalculoRapido().jogar() == score


def test_heranca():
    jogo = CalculoRapido()
    assert isinstance(jogo, Minijogo)
    assert jogo.nome == "Cálculo rápido"
