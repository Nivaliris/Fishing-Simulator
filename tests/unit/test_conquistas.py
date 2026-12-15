"Parte B — testa as estratégias e o desbloqueio único das conquistas."

import pytest

from achievements.catalogo import criar_conquistas
from achievements.conquista import Conquista
from achievements.progresso import Progresso
from achievements.strategies.capturas import EstrategiaCapturas
from achievements.strategies.estrategia import Estrategia
from achievements.strategies.pontuacao import EstrategiaPontuacao
from achievements.strategies.sequencia import EstrategiaSequencia
from demo import JogadorDemo


def registar(
    jogador: JogadorDemo, progresso: Progresso, score: int, capturou: bool
) -> None:
    jogador.registar(score, "Truta" if capturou else None)
    progresso.registar(score)


def test_estrategia_abstrata() -> None:
    with pytest.raises(TypeError):
        Estrategia(1)  # type: ignore[abstract]


@pytest.mark.parametrize("objetivo", [0, -1])
def test_objetivo_invalido(objetivo: int) -> None:
    with pytest.raises(ValueError):
        EstrategiaCapturas(objetivo)


@pytest.mark.parametrize("score", [-1, 50, 101])
def test_score_invalido(score: int) -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    with pytest.raises(ValueError):
        progresso.registar(score)
    assert progresso.pontos == progresso.capturas == 0


def test_progresso() -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    registar(jogador, progresso, 100, True)
    registar(jogador, progresso, 100, True)
    assert (progresso.pontos, progresso.capturas, progresso.sequencia) == (200, 2, 2)
    registar(jogador, progresso, 70, True)
    assert (progresso.ultimo_score, progresso.sequencia) == (70, 0)
    registar(jogador, progresso, 0, False)
    assert (progresso.pontos, progresso.capturas, progresso.sequencia) == (270, 3, 0)


@pytest.mark.parametrize("objetivo", [1, 10, 25])
def test_capturas(objetivo: int) -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    estrategia = EstrategiaCapturas(objetivo)
    for _ in range(objetivo - 1):
        registar(jogador, progresso, 70, True)
    assert not estrategia.atingiu(progresso)
    registar(jogador, progresso, 0, False)
    assert not estrategia.atingiu(progresso)
    registar(jogador, progresso, 70, True)
    assert estrategia.atingiu(progresso)


@pytest.mark.parametrize("objetivo", [500, 1000])
def test_pontuacao_total(objetivo: int) -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    estrategia = EstrategiaPontuacao(objetivo)
    for _ in range(objetivo // 100 - 1):
        registar(jogador, progresso, 100, True)
    assert not estrategia.atingiu(progresso)
    registar(jogador, progresso, 100, True)
    assert estrategia.atingiu(progresso)


def test_pontuacao_individual() -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    estrategia = EstrategiaPontuacao(100, False)
    registar(jogador, progresso, 70, True)
    registar(jogador, progresso, 70, True)
    assert not estrategia.atingiu(progresso)
    registar(jogador, progresso, 100, True)
    assert estrategia.atingiu(progresso)


@pytest.mark.parametrize("objetivo", [3, 5])
@pytest.mark.parametrize("interrupcao", [0, 40, 70])
def test_sequencia(objetivo: int, interrupcao: int) -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    estrategia = EstrategiaSequencia(objetivo)
    for _ in range(objetivo - 1):
        registar(jogador, progresso, 100, True)
    assert not estrategia.atingiu(progresso)
    registar(jogador, progresso, interrupcao, interrupcao != 0)
    assert not estrategia.atingiu(progresso)
    for _ in range(objetivo):
        registar(jogador, progresso, 100, True)
    assert estrategia.atingiu(progresso)


def test_desbloqueio_unico() -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    conquista = Conquista("Teste", "Capturar 1 peixe.", EstrategiaCapturas(1))
    assert not conquista.desbloqueada
    assert not conquista.verificar(progresso)
    registar(jogador, progresso, 70, True)
    assert conquista.verificar(progresso)
    assert conquista.desbloqueada
    assert not conquista.verificar(progresso)


def test_catalogo_e_sessoes_independentes() -> None:
    conquistas = criar_conquistas()
    assert len(conquistas) == len({c.nome for c in conquistas}) == 8
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    registar(jogador, progresso, 100, True)
    assert [c.nome for c in conquistas if c.verificar(progresso)] == [
        "First Catch",
        "Perfect Catch",
    ]
    assert not any(c.desbloqueada for c in criar_conquistas())


@pytest.mark.parametrize(
    "scores,ultimo,sequencia",
    [
        ([], 70, 0),
        ([40], 70, 0),
        ([70], 100, 1),
        ([100, 100], 100, 1),
        ([100, 100], 70, 0),
        ([70, 100], 100, 2),
    ],
)
def test_historico_impossivel(scores: list[int], ultimo: int, sequencia: int) -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    for score in scores:
        jogador.registar(score, "Truta" if score else None)
    with pytest.raises(ValueError):
        progresso.restaurar(ultimo, sequencia)
    assert progresso.ultimo_score == progresso.sequencia == 0


def test_progresso_consulta_jogador_sem_duplicacao() -> None:
    jogador = JogadorDemo()
    progresso = Progresso(jogador)
    jogador.registar(70, "Truta")
    # Os totais refletem o jogador mesmo antes de notificar o observador.
    assert progresso.pontos == 70
    assert progresso.capturas == 1
    progresso.registar(70)
    assert progresso.pontos == 70
    assert progresso.capturas == 1
    assert jogador.tentativas == 1
