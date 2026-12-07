"""Parte B — testes da sequência com relógio e aleatoriedade simulados."""

from unittest.mock import patch

import pytest

from minijogos.minijogo import Minijogo
from minijogos.sequencia import Sequencia


@pytest.mark.parametrize(
    "resposta,tempo,score",
    [
        ("01234", 2, 100),
        ("0 1 2 3 4", 5, 70),
        ("01234", 8, 40),
        ("01234", 11, 0),
        ("1234", 1, 0),
        ("", 1, 0),
        ("abc", 1, 0),
    ],
)
def test_jogar(resposta: str, tempo: float, score: int):
    with (
        patch("minijogos.sequencia.random.randint", side_effect=[0, 1, 2, 3, 4]),
        patch("minijogos.sequencia.time.monotonic", side_effect=[0, tempo]),
        patch("builtins.input", return_value=resposta),
    ):
        assert Sequencia().jogar() == score


def test_heranca():
    jogo = Sequencia()
    assert isinstance(jogo, Minijogo)
    assert jogo.nome == "Sequência"
