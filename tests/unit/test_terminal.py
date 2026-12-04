"""Parte B — testes da apresentação e compatibilidade sem cores."""

from unittest.mock import patch

from utils.terminal import Terminal


def test_cores_ativas(monkeypatch):
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.setenv("TERM", "xterm")
    with patch("sys.stdout.isatty", return_value=True):
        assert Terminal.colorir("BOA!", Terminal.VERDE) == "\033[32mBOA!\033[0m"


def test_sem_terminal():
    with patch("sys.stdout.isatty", return_value=False):
        assert Terminal.colorir("Texto", Terminal.CIANO) == "Texto"


def test_no_color(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    with patch("sys.stdout.isatty", return_value=True):
        assert Terminal.colorir("Texto", Terminal.CIANO) == "Texto"


def test_terminal_dumb(monkeypatch):
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.setenv("TERM", "dumb")
    with patch("sys.stdout.isatty", return_value=True):
        assert Terminal.colorir("Texto", Terminal.CIANO) == "Texto"


def test_ler():
    with patch("builtins.input", return_value="1") as entrada:
        assert Terminal.ler("Escolha: ") == "1"
    entrada.assert_called_once_with("Escolha: ")
