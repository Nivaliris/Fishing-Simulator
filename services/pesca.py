import random

from models.peixe import Peixe
from services.peixe_factory import PeixeFactory


class SistemaPesca:
    """Seleciona espécies e resolve capturas conforme o resultado do minijogo."""

    def __init__(
        self,
        rng: random.Random | None = None,
        factory: PeixeFactory | None = None,
    ) -> None:
        self._rng = rng if rng is not None else random.Random()
        self._factory = factory if factory is not None else PeixeFactory(self._rng)

    def capturar(self, score: int) -> Peixe | None:
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        if score == 0:
            return None
        especies = self._factory.catalogo()
        # A seleção é uniforme; a chance base atua apenas no teste de captura.
        especie = self._rng.choice(especies)
        chance_efetiva = especie.chance * score / 100
        if self._rng.random() * 100 >= chance_efetiva:
            return None
        return self._factory.criar(especie.nome)

    def catalogo(self) -> str:
        return "\n".join(
            f"{peixe.nome} | {peixe.raridade.value} | {peixe.chance:g}%"
            for peixe in self._factory.catalogo()
        )
