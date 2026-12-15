"Parte B — minijogo de adivinhação com três tentativas."

import random
import time

from utils.terminal import Terminal

from .minijogo import Minijogo


class Precisao(Minijogo):
    "Classe que herda Minijogo para avaliar a adivinhação de um número."

    def __init__(self, limites: tuple[float, float, float] = (3, 6, 10)) -> None:
        super().__init__("Precisão", limites)

    def jogar(self) -> int:
        segredo = random.randint(1, 10)
        print("Adivinha o número de 1 a 10. Tens três tentativas.")
        # O tempo acumula entre tentativas; não reinicia após uma pista.
        inicio = time.monotonic()
        for tentativa in range(1, 4):
            resposta = Terminal.ler(f"Tentativa {tentativa}/3: ")
            segundos = time.monotonic() - inicio
            if segundos > self._limites[2]:
                return 0
            try:
                numero = int(resposta)
                if not 1 <= numero <= 10:
                    raise ValueError
            except ValueError:
                print("Número inválido. Perdeste uma tentativa.")
                continue
            if numero == segredo:
                return self.avaliar(segundos, True)
            if tentativa < 3:
                print("O número é maior." if numero < segredo else "O número é menor.")
        return 0
