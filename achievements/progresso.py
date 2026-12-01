"Parte B — dados necessários para avaliar as conquistas."


class Progresso:
    "Classe que guarda os dados usados pelas estratégias de conquistas."

    def __init__(self) -> None:
        self.capturas = 0
        self.pontos = 0
        self.ultimo_score = 0
        self.sequencia = 0

    def registar(self, score: int, capturou: bool) -> None:
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        self.ultimo_score = score
        self.pontos += score
        if capturou:
            self.capturas += 1
        # Uma classificação inferior a BOA interrompe a sequência.
        if score == 100:
            self.sequencia += 1
        else:
            self.sequencia = 0
