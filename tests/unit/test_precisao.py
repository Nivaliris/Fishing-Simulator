"""Parte B — testes das tentativas, pistas e tempo acumulado."""

from unittest.mock import patch

import pytest

from minijogos.minijogo import Minijogo
from minijogos.precisao import Precisao


@pytest.mark.parametrize(
    "respostas,tempos,score",
    [
        (["5"], [0, 2], 100),
        (["2", "5"], [0, 2, 5], 70),
        (["8", "2", "5"], [0, 2, 5, 9], 40),
        (["2", "3", "4"], [0, 1, 2, 3], 0),
        (["abc", "0", "5"], [0, 1, 2, 3], 100),
        (["11", "", "abc"], [0, 1, 2, 3], 0),
        (["5"], [0, 11], 0),
        (["2", "5"], [0, 4, 11], 0),
    ],
)
def test_jogar(respostas: list[str], tempos: list[int], score: int):
    with (
        patch("minijogos.precisao.random.randint", return_value=5),
        patch("minijogos.precisao.time.monotonic", side_effect=tempos),
        patch("builtins.input", side_effect=respostas) as entrada,
    ):
        assert Precisao().jogar() == score
        assert entrada.call_count == len(respostas)


def test_pistas(capsys: pytest.CaptureFixture[str]):
    with (
        patch("minijogos.precisao.random.randint", return_value=5),
        patch("minijogos.precisao.time.monotonic", side_effect=[0, 1, 2, 3]),
        patch("builtins.input", side_effect=["2", "8", "5"]),
    ):
        assert Precisao().jogar() == 100
    texto = capsys.readouterr().out
    assert "O número é maior." in texto
    assert "O número é menor." in texto


def test_heranca():
    jogo = Precisao()
    assert isinstance(jogo, Minijogo)
    assert jogo.nome == "Precisão"
