"Parte B — minijogo de operações aritméticas simples."

import random
import time

from utils.terminal import Terminal

from .minijogo import Minijogo


class CalculoRapido(Minijogo):
    "Classe que herda Minijogo para avaliar respostas a cálculos simples."

    def __init__(self, limites: tuple[float, float, float] = (3, 6, 10)) -> None:
        super().__init__("Cálculo rápido", limites)

    def jogar(self) -> int:
        a, b = random.randint(1, 10), random.randint(1, 10)
        operador = random.choice(["+", "-"])
        correto = a + b if operador == "+" else a - b
        print(f"{a} {operador} {b} = ?")
        # Iniciamos a contagem depois de apresentar a operação ao jogador.
        inicio = time.monotonic()
        resposta = Terminal.ler("Resposta: ")
        segundos = time.monotonic() - inicio
        # Uma resposta não numérica conta como falha, sem terminar o jogo.
        try:
            return self.avaliar(segundos, int(resposta) == correto)
        except ValueError:
            return 0
