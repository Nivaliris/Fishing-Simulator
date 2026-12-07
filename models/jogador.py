from typing import Any

from models.peixe import Peixe


class Jogador:
    """Gere o progresso e o inventário de objetos Peixe por composição."""

    def __init__(self, nome: str = "Jogador") -> None:
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do jogador não pode estar vazio.")
        self._nome = nome.strip()
        self._pontos = 0
        self._tentativas = 0
        self._inventario: list[Peixe] = []

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def pontos(self) -> int:
        return self._pontos

    @property
    def tentativas(self) -> int:
        return self._tentativas

    @property
    def capturas(self) -> int:
        return len(self._inventario)

    def registar(self, score: int, peixe: object | None) -> None:
        """Regista os pontos do desafio, mesmo quando não há captura."""
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        if peixe is not None and not isinstance(peixe, Peixe):
            raise TypeError("A captura deve ser um objeto Peixe.")
        self._pontos += score
        self._tentativas += 1
        if isinstance(peixe, Peixe):
            self._inventario.append(peixe)

    def para_dict(self) -> dict[str, Any]:
        return {
            "nome": self.nome,
            "pontos": self.pontos,
            "tentativas": self.tentativas,
            "inventario": [peixe.para_dict() for peixe in self._inventario],
        }

    @classmethod
    def de_dict(cls, dados: dict[str, Any]) -> "Jogador":
        jogador = cls(dados["nome"])
        pontos = dados["pontos"]
        tentativas = dados["tentativas"]
        inventario = dados["inventario"]
        if type(pontos) is not int or type(tentativas) is not int:
            raise ValueError("Pontos e tentativas devem ser inteiros.")
        if not isinstance(inventario, list):
            raise ValueError("Inventário inválido.")
        if tentativas < len(inventario) or not 0 <= pontos <= tentativas * 100:
            raise ValueError("Progresso inválido.")
        jogador._pontos = pontos
        jogador._tentativas = tentativas
        jogador._inventario = [Peixe.de_dict(peixe) for peixe in inventario]
        return jogador

    def estatisticas(self) -> str:
        return (
            f"Nome: {self.nome}\nPontuação total: {self.pontos}\n"
            f"Tentativas: {self.tentativas}\nPeixes capturados: {self.capturas}"
        )

    def inventario(self) -> str:
        if not self._inventario:
            return "Inventário vazio."
        largura = max(len(peixe.nome) for peixe in self._inventario)
        linhas = [
            f"{peixe.nome:<{largura}} | {peixe.raridade.value:<8} | {peixe.peso:.2f} kg"
            for peixe in self._inventario
        ]
        return "\n".join(linhas + [f"Total de peixes: {self.capturas}"])
