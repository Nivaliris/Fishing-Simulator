"""Parte B — menu e integração com o contrato da parte A."""

import argparse
import random
import time
from importlib import import_module
from typing import Protocol

from minijogos.calculo_rapido import CalculoRapido
from minijogos.minijogo import Minijogo
from minijogos.precisao import Precisao
from minijogos.sequencia import Sequencia
from utils.terminal import Terminal

RESULTADOS = {100: "BOA!", 70: "OK!", 40: "MEH...", 0: "TENTASTE!"}


class Pesca(Protocol):
    """Contrato de integração; não implementa as regras da parte A."""

    def capturar(self, score: int) -> object | None: ...
    def catalogo(self) -> str: ...


class Jogador(Protocol):
    def registar(self, score: int, peixe: object | None) -> None: ...
    def inventario(self) -> str: ...
    def estatisticas(self) -> str: ...


class FishingSimulator:
    def __init__(
        self, pesca: Pesca, jogador: Jogador, minijogos: list[Minijogo] | None = None
    ) -> None:
        self._pesca = pesca
        self._jogador = jogador
        self._minijogos = (
            [Sequencia(), Precisao(), CalculoRapido()]
            if minijogos is None
            else minijogos
        )
        if not self._minijogos:
            raise ValueError("É necessário pelo menos um minijogo.")

    def pescar(self) -> None:
        Terminal.titulo("Pesca")
        print("A lançar a cana...")
        print("À espera de um peixe...")
        time.sleep(random.randint(1, 3))
        Terminal.mensagem("Um peixe mordeu o isco!", Terminal.AMARELO)
        minijogo = random.choice(self._minijogos)
        print()
        Terminal.mensagem(f"MINIJOGO: {minijogo.nome}", Terminal.AZUL)
        score = minijogo.jogar()
        peixe = self._pesca.capturar(score)
        # Os pontos contam mesmo quando o peixe escapa.
        self._jogador.registar(score, peixe)
        cores = {
            100: Terminal.VERDE,
            70: Terminal.CIANO,
            40: Terminal.AMARELO,
            0: Terminal.VERMELHO,
        }
        print()
        Terminal.mensagem(f"{RESULTADOS[score]} +{score} pontos", cores[score])
        print(f"Capturaste: {peixe}" if peixe is not None else "O peixe escapou!")

    def mostrar_menu(self) -> None:
        Terminal.titulo("Fishing Simulator")
        print(
            "[1] Pescar\n[2] Inventário\n[3] Estatísticas\n[4] Catálogo\n"
            "\n[M] Mostrar menu\n[0] Sair"
        )

    def executar(self) -> None:
        # O menu é apresentado uma vez e novamente apenas quando solicitado.
        self.mostrar_menu()
        while True:
            print()
            opcao = Terminal.ler("Escolha [M - Menu]: ").strip().lower()
            if opcao == "0":
                Terminal.mensagem("Até à próxima!", Terminal.CIANO)
                return
            if opcao == "m":
                self.mostrar_menu()
            elif opcao == "1":
                self.pescar()
            elif opcao == "2":
                Terminal.titulo("Inventário")
                print(self._jogador.inventario())
            elif opcao == "3":
                Terminal.titulo("Estatísticas")
                print(self._jogador.estatisticas())
            elif opcao == "4":
                Terminal.titulo("Catálogo")
                print(self._pesca.catalogo())
            else:
                Terminal.mensagem("Opção inválida.", Terminal.VERMELHO)


def main() -> None:
    parser = argparse.ArgumentParser(description="Fishing Simulator")
    parser.add_argument(
        "--demo", action="store_true", help="Testar com capturas simuladas"
    )
    args = parser.parse_args()
    if args.demo:
        from demo import JogadorDemo, PescaDemo

        print("Modo de demonstração — capturas simuladas.")
        jogo = FishingSimulator(PescaDemo(), JogadorDemo())
    else:
        # Importação tardia: os módulos A ainda podem conter apenas comentários.
        pesca = getattr(import_module("services.pesca"), "SistemaPesca", None)
        jogador = getattr(import_module("models.jogador"), "Jogador", None)
        if pesca is None or jogador is None:
            print("A parte A ainda não está disponível. Usa python main.py --demo.")
            return
        jogo = FishingSimulator(pesca(), jogador())
    try:
        jogo.executar()
    except (EOFError, KeyboardInterrupt):
        print("\nJogo terminado.")


if __name__ == "__main__":
    main()
