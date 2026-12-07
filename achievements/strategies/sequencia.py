"""Parte B — critério de sequencia."""

from achievements.progresso import Progresso
from achievements.strategies.estrategia import Estrategia


class EstrategiaSequencia(Estrategia):
    """Classe que herda Estrategia para verificar classificações BOA seguidas."""

    def atingiu(self, progresso: Progresso) -> bool:
        return progresso.sequencia >= self._objetivo

    def pode_ter_atingido(self, progresso: Progresso) -> bool:
        # Uma sequência histórica exige pelo menos 100 pontos por resultado BOA.
        return progresso.pontos >= self._objetivo * 100
