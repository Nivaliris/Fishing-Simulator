"Parte B — menu e integração com o contrato da parte A."

from __future__ import annotations

import argparse
import random
import time
from collections.abc import Callable
from pathlib import Path
from typing import TYPE_CHECKING, Protocol

from achievements.evento_pesca import EventoPesca
from achievements.gestor_conquistas import GestorConquistas
from achievements.observador import PublicadorPesca
from achievements.progresso import FonteProgresso
from minijogos.calculo_rapido import CalculoRapido
from minijogos.minijogo import Minijogo
from minijogos.precisao import Precisao
from minijogos.sequencia import Sequencia
from utils.terminal import Terminal

if TYPE_CHECKING:
    from services.gestor_save import GestorSave
    from utils.sessao import Sessao

RESULTADOS = {100: "BOA!", 70: "OK!", 40: "MEH...", 0: "TENTASTE!"}


class Pesca(Protocol):
    "Protocol que permite usar o sistema real ou uma implementação de demonstração."

    def capturar(self, score: int) -> object | None: ...
    def catalogo(self) -> str: ...


class Jogador(FonteProgresso, Protocol):
    "Protocol que define os dados e comportamentos do jogador usados pelo menu."

    def registar(self, score: int, peixe: object | None) -> None: ...
    def inventario(self) -> str: ...
    def estatisticas(self) -> str: ...


class FishingSimulator:
    "Classe que coordena os minijogos, o sistema de pesca, o jogador e as conquistas."

    def __init__(
        self,
        pesca: Pesca,
        jogador: Jogador,
        minijogos: list[Minijogo] | None = None,
        *,
        conquistas: GestorConquistas | None = None,
        guardar: Callable[[], None] | None = None,
    ) -> None:
        # A injeção de dependências permite usar o jogo real, o demo ou objetos de teste.
        self._pesca = pesca
        self._jogador = jogador
        self._minijogos = (
            [Sequencia(), Precisao(), CalculoRapido()]
            if minijogos is None
            else minijogos
        )
        if not self._minijogos:
            raise ValueError("É necessário pelo menos um minijogo.")

        # Cada sessão tem o seu gestor, inscrito para receber os eventos de pesca.
        self._conquistas = (
            GestorConquistas(jogador) if conquistas is None else conquistas
        )
        self._guardar = guardar
        self._publicador = PublicadorPesca()
        self._publicador.subscrever(self._conquistas)

    def pescar(self) -> None:
        Terminal.titulo("Pesca")
        print("A lançar a cana...")
        print("À espera de um peixe...")
        time.sleep(random.randint(1, 3))
        Terminal.mensagem("Um peixe mordeu o isco!", Terminal.AMARELO)
        # Todos os desafios implementam jogar(), por isso não precisamos de ifs por tipo.
        minijogo = random.choice(self._minijogos)
        print()
        Terminal.mensagem(f"MINIJOGO: {minijogo.nome}", Terminal.AZUL)
        score = minijogo.jogar()
        peixe = self._pesca.capturar(score)

        # Só registamos pontos quando existe uma captura válida.
        if score == 0 or peixe is None:
            score = 0
            peixe = None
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

        # Observer: as conquistas consultam os totais após atualizar o jogador.
        self._publicador.notificar(EventoPesca(score, peixe is not None))
        # Só guarda depois de ambos os componentes registarem a tentativa.
        if self._guardar is not None:
            self._guardar()

    def mostrar_menu(self) -> None:
        Terminal.titulo("Fishing Simulator")
        print(
            "[1] Pescar\n[2] Inventário\n[3] Estatísticas\n"
            "[4] Catálogo\n[5] Conquistas\n"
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
            elif opcao == "5":
                self._conquistas.mostrar()
            else:
                Terminal.mensagem("Opção inválida.", Terminal.VERMELHO)


def _iniciar_sessao(gestor: GestorSave) -> Sessao:
    "Carrega o progresso ou pede um nome quando não existe um save."
    from models.jogador import Jogador as JogadorReal
    from utils.sessao import Sessao

    try:
        sessao = Sessao.carregar(gestor)
    except FileNotFoundError:
        nome = Terminal.ler("Introduz o teu nome: ").strip()
        while not nome:
            Terminal.mensagem("O nome não pode estar vazio.", Terminal.VERMELHO)
            nome = Terminal.ler("Introduz o teu nome: ").strip()
        sessao = Sessao(JogadorReal(nome), gestor)
        sessao.guardar()
        print(f"Bem-vindo, {sessao.jogador.nome}!")
    else:
        print(f"Bem-vindo de volta, {sessao.jogador.nome}!")
    return sessao


def main(argv: list[str] | None = None) -> int:
    "Inicia o jogo e sinaliza erros de persistência sem destruir o save."
    parser = argparse.ArgumentParser(description="Fishing Simulator")
    parser.add_argument(
        "--demo", action="store_true", help="Testar com capturas simuladas"
    )
    parser.add_argument(
        "--save",
        type=Path,
        default=Path("saves/progresso.json"),
        help="Caminho do ficheiro de progresso (apenas no modo normal)",
    )
    args = parser.parse_args(argv)
    try:
        # O demo é independente da Parte A e nunca lê nem grava um save real.
        if args.demo:
            from demo import JogadorDemo, PescaDemo

            print("Modo de demonstração — capturas simuladas.")
            jogo = FishingSimulator(PescaDemo(), JogadorDemo())
        else:
            from services.gestor_save import GestorSave
            from services.pesca import SistemaPesca

            gestor = GestorSave(args.save)
            try:
                sessao = _iniciar_sessao(gestor)
            except (OSError, ValueError, TypeError, KeyError, OverflowError) as erro:
                Terminal.mensagem(
                    f"Não foi possível iniciar o progresso em {gestor.caminho}: {erro}",
                    Terminal.VERMELHO,
                )
                print(
                    "Nenhum progresso existente foi substituído. Verifica o ficheiro."
                )
                return 1
            jogo = FishingSimulator(
                SistemaPesca(),
                sessao.jogador,
                conquistas=sessao.conquistas,
                guardar=sessao.guardar,
            )
        jogo.executar()
    except (EOFError, KeyboardInterrupt):
        print("\nJogo terminado.")
    except OSError as erro:
        Terminal.mensagem(
            f"Não foi possível guardar o progresso: {erro}", Terminal.VERMELHO
        )
        print("A última tentativa pode não ter sido guardada.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
