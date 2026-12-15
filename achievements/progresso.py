"Parte B — dados necessários para avaliar as conquistas."

from typing import Protocol


class FonteProgresso(Protocol):
    "Contrato de leitura dos dados já mantidos pelo jogador."

    @property
    def pontos(self) -> int: ...
    @property
    def capturas(self) -> int: ...
    @property
    def tentativas(self) -> int: ...


class Progresso:
    "Consulta o jogador e mantém apenas o histórico próprio das conquistas."

    def __init__(self, fonte: FonteProgresso) -> None:
        # Os totais vêm do jogador; só guardamos o histórico próprio das conquistas.
        self._fonte = fonte
        self._ultimo_score = 0
        self._sequencia = 0

    @property
    def pontos(self) -> int:
        return self._fonte.pontos

    @property
    def capturas(self) -> int:
        return self._fonte.capturas

    @property
    def ultimo_score(self) -> int:
        return self._ultimo_score

    @property
    def sequencia(self) -> int:
        return self._sequencia

    def registar(self, score: int) -> None:
        "Regista o resultado após a atualização do jogador pelo menu."
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        self._ultimo_score = score
        # Uma classificação inferior a BOA interrompe a sequência.
        self._sequencia = self._sequencia + 1 if score == 100 else 0

    def restaurar(self, ultimo_score: int, sequencia: int) -> None:
        "Valida o histórico persistido antes de recuperar o estado."
        if type(ultimo_score) is not int or ultimo_score not in (0, 40, 70, 100):
            raise ValueError("Última classificação inválida.")
        if type(sequencia) is not int or not 0 <= sequencia <= self._fonte.tentativas:
            raise ValueError("Sequência inválida.")
        if (ultimo_score == 100) != (sequencia > 0):
            raise ValueError("Sequência incompatível com a última classificação.")
        if self._fonte.tentativas == 0 and ultimo_score != 0:
            raise ValueError("Histórico sem tentativas.")
        if max(ultimo_score, sequencia * 100) > self.pontos:
            raise ValueError("Histórico incompatível com a pontuação.")
        if sequencia:
            restantes = self._fonte.tentativas - sequencia
            # Antes de uma sequência parcial houve um resultado inferior a BOA.
            maximo_anterior = (restantes - 1) * 100 + 70 if restantes else 0
            if self.pontos - sequencia * 100 > maximo_anterior:
                raise ValueError("Sequência incompatível com a pontuação.")
        elif self._fonte.tentativas:
            if self.pontos - ultimo_score > (self._fonte.tentativas - 1) * 100:
                raise ValueError("Última classificação incompatível com a pontuação.")
        self._ultimo_score = ultimo_score
        self._sequencia = sequencia
