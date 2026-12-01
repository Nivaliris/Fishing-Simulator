"""Parte B — critério de capturas."""

from achievements.progresso import Progresso
from achievements.strategies.estrategia import Estrategia


class EstrategiaCapturas(Estrategia):
    """Classe que herda Estrategia para verificar o número de capturas."""

    def atingiu(self, progresso: Progresso) -> bool:
        return progresso.capturas >= self._objetivo
