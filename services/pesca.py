import random

from models.peixe import Peixe
from services.peixe_factory import PeixeFactory


class SistemaPesca:
    "Liga o resultado do minijogo à seleção de uma espécie através da Factory."

    def __init__(
        self,
        rng: random.Random | None = None,
        factory: PeixeFactory | None = None,
    ) -> None:
        # Recebemos o gerador por injeção para repetir sorteios nos testes.
        self._rng = rng if rng is not None else random.Random()
        self._factory = factory if factory is not None else PeixeFactory(self._rng)

    def capturar(self, score: int) -> Peixe | None:
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        # Um desafio falhado não permite capturas. Um desafio bem-sucedido garante uma.
        if score == 0:
            return None

        especies = self._factory.catalogo()
        # O desempenho altera a distribuição das espécies, não o sucesso da pesca.
        # Um expoente maior favorece mais os peixes comuns nos resultados inferiores.
        expoente = 100 / score
        pesos = [(especie.chance / 100) ** expoente for especie in especies]
        especie = self._rng.choices(especies, weights=pesos, k=1)[0]

        # A Factory cria um novo peixe com peso próprio para cada captura.
        return self._factory.criar(especie.nome)

    def catalogo(self) -> str:
        especies = self._factory.catalogo()
        scores = (100, 70, 40)

        # Calcula as probabilidades reais para cada classificação.
        totais = {
            score: sum((peixe.chance / 100) ** (100 / score) for peixe in especies)
            for score in scores
        }

        linhas = [
            f"{'Peixe':<12} {'Raridade':<12} "
            f"{'Chance com BOA!':>16} "
            f"{'Chance com OK!':>16} "
            f"{'Chance com MEH...':>18}",
            "-" * 77,
        ]

        for peixe in especies:
            chances = [
                (peixe.chance / 100) ** (100 / score) / totais[score] * 100
                for score in scores
            ]

            linhas.append(
                f"{peixe.nome:<12} {peixe.raridade.value:<12} "
                f"{chances[0]:>15.2f}% "
                f"{chances[1]:>15.2f}% "
                f"{chances[2]:>17.2f}%"
            )

        linhas.append("\nQuanto melhor o resultado, maior a chance de peixes raros.")

        return "\n".join(linhas)
