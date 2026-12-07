import random

from models.peixe import Peixe


class PeixeFactory:
    """Centraliza o catálogo e a criação de novas capturas com peso variável."""

    # Nome, probabilidade base em percentagem, peso mínimo e máximo em kg.
    _ESPECIES = (
        ("Sardinha", 85.0, 0.1, 0.4),
        ("Carapau", 65.0, 0.2, 1.0),
        ("Robalo", 40.0, 0.5, 5.0),
        ("Atum", 15.0, 5.0, 30.0),
        ("Espadarte", 5.0, 20.0, 100.0),
    )

    def __init__(self, rng: random.Random | None = None) -> None:
        self._rng = rng if rng is not None else random.Random()

    def criar(self, nome: str) -> Peixe:
        for especie, chance, minimo, maximo in self._ESPECIES:
            if especie == nome:
                return Peixe(especie, chance, self._rng.uniform(minimo, maximo))
        raise ValueError(f"Espécie desconhecida: {nome}")

    def catalogo(self) -> list[Peixe]:
        """Devolve exemplares de referência, sem consumir números aleatórios."""
        return [
            Peixe(nome, chance, minimo)
            for nome, chance, minimo, _ in self._ESPECIES
        ]
