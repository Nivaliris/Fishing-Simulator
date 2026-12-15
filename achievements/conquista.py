"Parte B — uma conquista delega a avaliação na sua estratégia."

from achievements.progresso import Progresso
from achievements.strategies.estrategia import Estrategia


class Conquista:
    "Classe que liga uma conquista à estratégia que verifica o seu requisito."

    def __init__(self, nome: str, descricao: str, estrategia: Estrategia) -> None:
        self.nome = nome
        self.descricao = descricao
        # Strategy: cada conquista recebe o critério a utilizar no construtor.
        self._estrategia = estrategia
        self._desbloqueada = False

    @property
    def desbloqueada(self) -> bool:
        return self._desbloqueada

    def pode_ter_sido_desbloqueada(self, progresso: Progresso) -> bool:
        return self._estrategia.pode_ter_atingido(progresso)

    def restaurar(self) -> None:
        "Recupera um desbloqueio anterior sem emitir uma nova notificação."
        self._desbloqueada = True

    def verificar(self, progresso: Progresso) -> bool:
        # Delega a verificação na estratégia e notifica apenas o primeiro desbloqueio.
        if not self._desbloqueada and self._estrategia.atingiu(progresso):
            self._desbloqueada = True
            return True
        return False
