"""Parte B — contrato comum dos critérios de desbloqueio."""

from abc import ABC, abstractmethod

from achievements.progresso import Progresso


class Estrategia(ABC):
    """Classe abstrata que define como verificar um requisito de conquista."""

    def __init__(self, objetivo: int) -> None:
        if objetivo <= 0:
            raise ValueError("O objetivo deve ser positivo.")
        self._objetivo = objetivo

    def pode_ter_atingido(self, progresso: Progresso) -> bool:
        """Verifica requisitos cumulativos que permanecem verdadeiros."""
        return self.atingiu(progresso)

    @abstractmethod
    def atingiu(self, progresso: Progresso) -> bool:
        """Verifica se o progresso satisfaz o critério."""
        pass
