"Parte B — minijogo de reprodução de uma sequência."

import random
import time

from utils.terminal import Terminal

from .minijogo import Minijogo


class Sequencia(Minijogo):
    "Classe que herda Minijogo para avaliar a reprodução de algarismos."

    def __init__(self, limites: tuple[float, float, float] = (3, 6, 10)):
        super().__init__("Sequência", limites)

    def jogar(self) -> int:
        numeros = [str(random.randint(0, 9)) for _ in range(5)]
        print("Repete os cinco algarismos:", " ".join(numeros))
        # O relógio começa apenas quando o desafio já foi apresentado.
        inicio = time.monotonic()
        resposta = "".join(Terminal.ler("Resposta: ").split())
        return self.avaliar(time.monotonic() - inicio, resposta == "".join(numeros))
