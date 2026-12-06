# Parte A — classe SistemaPesca.

import random
from Peixe import Peixe


class Pescar:
    """Gere a tentativa de pesca e o cálculo de pontuação."""

    def __init__(self, peixes_disponiveis: list[Peixe], rng: random.Random | None = None) -> None:
        if not peixes_disponiveis:
            raise ValueError("A lista de peixes disponíveis não pode estar vazia.")
        self._peixes = list(peixes_disponiveis)
        self._rng = rng if rng is not None else random.Random()

    @property
    def peixes_disponiveis(self) -> list[Peixe]:
        return list(self._peixes)

    def _calcular_pontos(self, peixe: Peixe | None) -> int:
        if peixe is None:
            return 0
        # Quanto menor a chance de apanhar, maior a recompensa base + bónus pelo peso
        base_raridade = max(10, int(100 - peixe.chance))
        bonus_peso = int(round(peixe.peso * 20))
        return base_raridade + bonus_peso

    def tentar_pescar(self) -> tuple[Peixe | None, int]:
        """Realiza uma tentativa de pesca e devolve (peixe_ou_none, pontuacao)."""
        # Escolhe um peixe ponderado pela sua chance
        pesos_sorteio = [max(0.1, peixe.chance) for peixe in self._peixes]
        peixe_sorteado = self._rng.choices(self._peixes, weights=pesos_sorteio, k=1)[0]

        # Teste de sucesso com base na chance do peixe (0 a 100)
        sucesso = self._rng.uniform(0, 100) <= peixe_sorteado.chance
        if not sucesso:
            return None, 0

        pontos = self._calcular_pontos(peixe_sorteado)
        return peixe_sorteado, pontos