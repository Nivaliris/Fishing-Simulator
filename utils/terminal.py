"""Parte B — apresentação reutilizável do jogo no terminal."""

import os
import sys


class Terminal:
    """Classe que centraliza a apresentação usada pelo menu e minijogos."""

    CIANO = "36"
    VERDE = "32"
    AMARELO = "33"
    VERMELHO = "31"
    AZUL = "94"

    @staticmethod
    def colorir(texto: str, cor: str) -> str:
        # Não emitir códigos ANSI em ficheiros, testes ou terminais sem cor.
        if not sys.stdout.isatty() or "NO_COLOR" in os.environ:
            return texto
        if os.environ.get("TERM") == "dumb":
            return texto
        return f"\033[{cor}m{texto}\033[0m"

    @classmethod
    def titulo(cls, texto: str) -> None:
        linha = f"\n--- {texto.upper()} {'-' * max(1, 30 - len(texto))}"
        print(cls.colorir(linha, cls.CIANO))

    @classmethod
    def mensagem(cls, texto: str, cor: str) -> None:
        print(cls.colorir(texto, cor))

    @classmethod
    def ler(cls, texto: str) -> str:
        return input(cls.colorir(texto, cls.CIANO))
