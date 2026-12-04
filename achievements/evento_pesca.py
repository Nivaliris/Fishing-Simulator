"Parte B — dados comunicados no final de uma tentativa de pesca."


class EventoPesca:
    "Classe que liga o jogo aos observadores através do resultado da pesca."

    def __init__(self, score: int, capturou: bool) -> None:
        self.score = score
        self.capturou = capturou
