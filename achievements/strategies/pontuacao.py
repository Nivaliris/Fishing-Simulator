"""Parte B — critério de pontuação total ou de uma tentativa."""

from achievements.progresso import Progresso
from achievements.strategies.estrategia import Estrategia


class EstrategiaPontuacao(Estrategia):
    """Classe que herda Estrategia para verificar pontos totais ou individuais."""

    def __init__(self, objetivo: int, acumulada: bool = True) -> None:
        super().__init__(objetivo)
        self._acumulada = acumulada

    def atingiu(self, progresso: Progresso) -> bool:
        # Uma conquista pode exigir pontos totais ou um único bom resultado.
        if self._acumulada:
            return progresso.pontos >= self._objetivo
        return progresso.ultimo_score >= self._objetivo

    def pode_ter_atingido(self, progresso: Progresso) -> bool:
        # Mesmo um resultado individual anterior exige pontos acumulados suficientes.
        return progresso.pontos >= self._objetivo
