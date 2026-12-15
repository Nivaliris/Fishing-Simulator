"Parte B — integração das conquistas com os eventos do jogo."

from typing import Any

from achievements.catalogo import criar_conquistas
from achievements.evento_pesca import EventoPesca
from achievements.observador import Observador
from achievements.progresso import FonteProgresso, Progresso
from utils.terminal import Terminal


class GestorConquistas(Observador):
    "Classe que liga os eventos de pesca às estratégias de desbloqueio."

    def __init__(self, fonte: FonteProgresso) -> None:
        self._progresso = Progresso(fonte)
        self._conquistas = criar_conquistas()

    def atualizar(self, evento: EventoPesca) -> None:
        # O jogador já foi atualizado; regista apenas o histórico das conquistas.
        self._progresso.registar(evento.score)
        # O gestor não conhece os critérios: cada conquista usa a sua estratégia.
        for conquista in self._conquistas:
            if conquista.verificar(self._progresso):
                Terminal.mensagem(
                    f"CONQUISTA DESBLOQUEADA: {conquista.nome}", Terminal.AMARELO
                )
                print(conquista.descricao)

    def para_dict(self) -> dict[str, Any]:
        "Guarda apenas o histórico que não pode ser deduzido do jogador."
        return {
            "ultimo_score": self._progresso.ultimo_score,
            "sequencia": self._progresso.sequencia,
            "desbloqueadas": [c.nome for c in self._conquistas if c.desbloqueada],
        }

    @classmethod
    def de_dict(
        cls, fonte: FonteProgresso, dados: dict[str, Any]
    ) -> "GestorConquistas":
        gestor = cls(fonte)
        gestor._progresso.restaurar(dados["ultimo_score"], dados["sequencia"])
        nomes = dados["desbloqueadas"]
        if not isinstance(nomes, list) or not all(isinstance(n, str) for n in nomes):
            raise ValueError("Lista de conquistas inválida.")
        validos = {c.nome for c in gestor._conquistas}
        if len(set(nomes)) != len(nomes) or not set(nomes) <= validos:
            raise ValueError("Conquistas desconhecidas ou duplicadas.")
        for conquista in gestor._conquistas:
            # Um requisito atualmente satisfeito não pode estar bloqueado no save.
            if conquista.verificar(gestor._progresso) and conquista.nome not in nomes:
                raise ValueError("Conquistas incompatíveis com o progresso.")
            if conquista.nome in nomes:
                if not conquista.pode_ter_sido_desbloqueada(gestor._progresso):
                    raise ValueError("Desbloqueio incompatível com o progresso.")
                conquista.restaurar()
        return gestor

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
