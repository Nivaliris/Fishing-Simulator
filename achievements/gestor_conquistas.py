"Parte B — integração das conquistas com os eventos do jogo."

from achievements.catalogo import criar_conquistas
from achievements.evento_pesca import EventoPesca
from achievements.observador import Observador
from achievements.progresso import Progresso
from utils.terminal import Terminal


class GestorConquistas(Observador):
    "Classe que liga os eventos de pesca às estratégias de desbloqueio."

    def __init__(self) -> None:
        self._progresso = Progresso()
        self._conquistas = criar_conquistas()

    def atualizar(self, evento: EventoPesca) -> None:
        # Atualiza o progresso uma única vez antes de verificar as conquistas.
        self._progresso.registar(evento.score, evento.capturou)
        for conquista in self._conquistas:
            if conquista.verificar(self._progresso):
                Terminal.mensagem(
                    f"CONQUISTA DESBLOQUEADA: {conquista.nome}", Terminal.AMARELO
                )
                print(conquista.descricao)

    def mostrar(self) -> None:
        Terminal.titulo("Conquistas")
        for conquista in self._conquistas:
            estado = "Desbloqueada" if conquista.desbloqueada else "Bloqueada"
            cor = Terminal.VERDE if conquista.desbloqueada else Terminal.CIANO
            Terminal.mensagem(f"[{estado}] {conquista.nome}", cor)
            print(f"  {conquista.descricao}")
        total = sum(conquista.desbloqueada for conquista in self._conquistas)
        print(f"\nConquistas: {total}/{len(self._conquistas)}")
        print(f"Capturas: {self._progresso.capturas}")
        print(f"Pontos: {self._progresso.pontos}")
        print(f"BOA consecutivos: {self._progresso.sequencia}")
