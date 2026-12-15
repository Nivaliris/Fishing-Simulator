"Parte B — comunicação entre o jogo e os objetos interessados na pesca."

from abc import ABC, abstractmethod

from achievements.evento_pesca import EventoPesca


class Observador(ABC):
    "Classe abstrata que define como um observador recebe eventos de pesca."

    @abstractmethod
    def atualizar(self, evento: EventoPesca) -> None:
        "Recebe o resultado de uma tentativa de pesca."
        pass


class PublicadorPesca:
    "Classe que liga o jogo aos observadores sem conhecer as suas regras."

    def __init__(self) -> None:
        self._observadores: list[Observador] = []

    def subscrever(self, observador: Observador) -> None:
        # Evita que o mesmo observador receba o resultado duas vezes.
        if observador not in self._observadores:
            self._observadores.append(observador)

    def notificar(self, evento: EventoPesca) -> None:
        # O publicador comunica pelo contrato Observador, sem conhecer as subclasses.
        for observador in self._observadores:
            observador.atualizar(evento)
