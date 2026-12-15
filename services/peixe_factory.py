import random

from models.peixe import Peixe


class PeixeFactory:
    "Classe que centraliza a criação dos peixes e os dados de cada espécie."

    # Nome, índice de frequência (0 a 100), peso mínimo e máximo em kg.
    # O catálogo fica num único local para evitar repetir dados das espécies.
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
        # Cada captura é independente, mesmo quando pertence à mesma espécie.
        for especie, chance, minimo, maximo in self._ESPECIES:
            if especie == nome:
                return Peixe(especie, chance, self._rng.uniform(minimo, maximo))
        raise ValueError(f"Espécie desconhecida: {nome}")

    def catalogo(self) -> list[Peixe]:
        "Devolve referências para o catálogo sem alterar a sequência de sorteios."
        return [
            Peixe(nome, chance, minimo) for nome, chance, minimo, _ in self._ESPECIES
        ]
