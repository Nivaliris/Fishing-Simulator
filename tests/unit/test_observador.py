"""Parte B — testa a comunicação entre o publicador e os observadores."""

from unittest.mock import Mock

import pytest

from achievements.evento_pesca import EventoPesca
from achievements.gestor_conquistas import GestorConquistas
from achievements.observador import Observador, PublicadorPesca
from demo import JogadorDemo


def test_observador_abstrato() -> None:
    with pytest.raises(TypeError):
        Observador()  # type: ignore[abstract]


def test_notificar_varios_observadores() -> None:
    publicador = PublicadorPesca()
    primeiro = Mock(spec=Observador)
    segundo = Mock(spec=Observador)
    evento = EventoPesca(100, True)
    publicador.subscrever(primeiro)
    publicador.subscrever(segundo)
    publicador.subscrever(primeiro)
    publicador.notificar(evento)
    primeiro.atualizar.assert_called_once_with(evento)
    segundo.atualizar.assert_called_once_with(evento)


def test_publicador_sem_observadores() -> None:
    PublicadorPesca().notificar(EventoPesca(0, False))


def test_gestor_notifica_apenas_uma_vez(capsys):
    jogador = JogadorDemo()
    gestor = GestorConquistas(jogador)
    jogador.registar(100, "Truta")
    gestor.atualizar(EventoPesca(100, True))
    saida = capsys.readouterr().out
    assert "CONQUISTA DESBLOQUEADA: First Catch" in saida
    assert "CONQUISTA DESBLOQUEADA: Perfect Catch" in saida
    jogador.registar(100, "Truta")
    gestor.atualizar(EventoPesca(100, True))
    assert capsys.readouterr().out == ""
    gestor.mostrar()
    saida = capsys.readouterr().out
    assert "Conquistas: 2/8" in saida
    assert "Capturas: 2" in saida
    assert "Pontos: 200" in saida
    assert "BOA consecutivos: 2" in saida


def test_gestor_fuga_e_sessoes_independentes(capsys):
    jogador = JogadorDemo()
    gestor = GestorConquistas(jogador)
    jogador.registar(100, None)
    gestor.atualizar(EventoPesca(100, False))
    saida = capsys.readouterr().out
    assert "Perfect Catch" in saida
    assert "First Catch" not in saida
    GestorConquistas(JogadorDemo()).mostrar()
    assert "Conquistas: 0/8" in capsys.readouterr().out


def test_gestor_desbloqueia_todas(capsys):
    jogador = JogadorDemo()
    gestor = GestorConquistas(jogador)
    for _ in range(25):
        jogador.registar(100, "Truta")
        gestor.atualizar(EventoPesca(100, True))
    saida = capsys.readouterr().out
    assert saida.count("CONQUISTA DESBLOQUEADA:") == 8
    gestor.mostrar()
    assert "Conquistas: 8/8" in capsys.readouterr().out
