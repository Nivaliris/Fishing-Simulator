"Parte B — contrato e avaliação temporal dos minijogos."

from abc import ABC, abstractmethod
from math import isfinite


class Minijogo(ABC):
    "Classe abstrata que define os desafios e a avaliação pelo tempo."

    def __init__(
        self, nome: str, limites: tuple[float, float, float] = (3, 6, 10)
    ) -> None:
        # Os limites são inclusivos e configuráveis para cada desafio.
        if (
            len(limites) != 3
            or not all(isfinite(limite) for limite in limites)
            or not 0 < limites[0] < limites[1] < limites[2]
        ):
            raise ValueError("Os limites devem ser finitos, positivos e crescentes.")
        self._nome = nome
        self._limites = limites

    @property
    def nome(self) -> str:
        return self._nome

    def avaliar(self, segundos: float, acertou: bool) -> int:
        "Classifica uma resposta correta pelo tempo total decorrido."
        if not isfinite(segundos) or segundos < 0:
            raise ValueError("Tempo inválido.")
        # A avaliação é comum aos três desafios; cada subclasse só define como se joga.
        if acertou:
            for limite, pontos in zip(self._limites, (100, 70, 40)):
                if segundos <= limite:
                    return pontos
        return 0

    @abstractmethod
    def jogar(self) -> int:
        "Executa o desafio e devolve 100, 70, 40 ou 0 pontos."
        pass
