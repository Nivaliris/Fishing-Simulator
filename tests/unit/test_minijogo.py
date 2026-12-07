"""Parte B — testes do contrato e dos limites de pontuação."""

from typing import Any

import pytest

from minijogos.minijogo import Minijogo
from minijogos.sequencia import Sequencia


def test_classe_abstrata():
    classe: Any = Minijogo
    with pytest.raises(TypeError):
        classe("Teste")


@pytest.mark.parametrize(
    "tempo,score",
    [(0, 100), (3, 100), (3.001, 70), (6, 70), (6.001, 40), (10, 40), (10.001, 0)],
)
def test_limites(tempo: float, score: int):
    assert Sequencia().avaliar(tempo, True) == score


@pytest.mark.parametrize("tempo", [0, 3, 6, 10, 11])
def test_resposta_errada(tempo: float):
    assert Sequencia().avaliar(tempo, False) == 0


@pytest.mark.parametrize("tempo", [-1, float("nan"), float("inf")])
def test_tempo_invalido(tempo: float):
    with pytest.raises(ValueError):
        Sequencia().avaliar(tempo, True)


@pytest.mark.parametrize(
    "limites", [(0, 6, 10), (3, 3, 10), (6, 3, 10), (3, 6, float("inf")), (1, 2)]
)
def test_limites_invalidos(limites: Any):
    with pytest.raises(ValueError):
        Sequencia(limites)


def test_limites_personalizados():
    jogo = Sequencia((5, 10, 15))
    assert jogo.avaliar(5, True) == 100
    assert jogo.avaliar(10, True) == 70
    assert jogo.avaliar(15, True) == 40
    assert jogo.avaliar(16, True) == 0
