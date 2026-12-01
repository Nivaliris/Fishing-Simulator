"""Parte B — testa as estratégias e o desbloqueio único das conquistas."""

import pytest

from achievements.catalogo import criar_conquistas
from achievements.conquista import Conquista
from achievements.progresso import Progresso
from achievements.strategies.capturas import EstrategiaCapturas
from achievements.strategies.estrategia import Estrategia
from achievements.strategies.pontuacao import EstrategiaPontuacao
from achievements.strategies.sequencia import EstrategiaSequencia


def test_estrategia_abstrata() -> None:
    with pytest.raises(TypeError):
        Estrategia(1)  # type: ignore[abstract]


@pytest.mark.parametrize("objetivo", [0, -1])
def test_objetivo_invalido(objetivo: int) -> None:
    with pytest.raises(ValueError):
        EstrategiaCapturas(objetivo)


@pytest.mark.parametrize("score", [-1, 50, 101])
def test_score_invalido(score: int) -> None:
    progresso = Progresso()
    with pytest.raises(ValueError):
        progresso.registar(score, True)
    assert progresso.pontos == progresso.capturas == 0


def test_progresso() -> None:
    progresso = Progresso()
    progresso.registar(100, False)
    progresso.registar(100, True)
    assert (progresso.pontos, progresso.capturas, progresso.sequencia) == (200, 1, 2)
    progresso.registar(70, True)
    assert (progresso.ultimo_score, progresso.sequencia) == (70, 0)


@pytest.mark.parametrize("objetivo", [1, 10, 25])
def test_capturas(objetivo: int) -> None:
    progresso = Progresso()
    estrategia = EstrategiaCapturas(objetivo)
    for _ in range(objetivo - 1):
        progresso.registar(70, True)
    assert not estrategia.atingiu(progresso)
    progresso.registar(70, False)
    assert not estrategia.atingiu(progresso)
    progresso.registar(70, True)
    assert estrategia.atingiu(progresso)


@pytest.mark.parametrize("objetivo", [500, 1000])
def test_pontuacao_total(objetivo: int) -> None:
    progresso = Progresso()
    estrategia = EstrategiaPontuacao(objetivo)
    for _ in range(objetivo // 100 - 1):
        progresso.registar(100, False)
    assert not estrategia.atingiu(progresso)
    progresso.registar(100, False)
    assert estrategia.atingiu(progresso)


def test_pontuacao_individual() -> None:
    progresso = Progresso()
    estrategia = EstrategiaPontuacao(100, False)
    progresso.registar(70, True)
    progresso.registar(70, True)
    assert not estrategia.atingiu(progresso)
    progresso.registar(100, False)
    assert estrategia.atingiu(progresso)


@pytest.mark.parametrize("objetivo", [3, 5])
@pytest.mark.parametrize("interrupcao", [0, 40, 70])
def test_sequencia(objetivo: int, interrupcao: int) -> None:
    progresso = Progresso()
    estrategia = EstrategiaSequencia(objetivo)
    for _ in range(objetivo - 1):
        progresso.registar(100, True)
    assert not estrategia.atingiu(progresso)
    progresso.registar(interrupcao, True)
    assert not estrategia.atingiu(progresso)
    for _ in range(objetivo):
        progresso.registar(100, True)
    assert estrategia.atingiu(progresso)


def test_desbloqueio_unico() -> None:
    progresso = Progresso()
    conquista = Conquista("Teste", "Capturar 1 peixe.", EstrategiaCapturas(1))
    assert not conquista.desbloqueada
    assert not conquista.verificar(progresso)
    progresso.registar(70, True)
    assert conquista.verificar(progresso)
    assert conquista.desbloqueada
    assert not conquista.verificar(progresso)


def test_catalogo_e_sessoes_independentes() -> None:
    conquistas = criar_conquistas()
    assert len(conquistas) == len({c.nome for c in conquistas}) == 8
    progresso = Progresso()
    progresso.registar(100, True)
    assert [c.nome for c in conquistas if c.verificar(progresso)] == [
        "First Catch",
        "Perfect Catch",
    ]
    assert not any(c.desbloqueada for c in criar_conquistas())
