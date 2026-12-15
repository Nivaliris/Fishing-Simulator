from typing import Any

from models.peixe import Peixe


class Jogador:
    "Classe que gere os dados do jogador e agrega objetos Peixe no inventário."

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
        # O total de capturas é calculado sem manter um segundo contador.
        return len(self._inventario)

    def registar(self, score: int, peixe: object | None) -> None:
        "Regista o resultado final de uma tentativa, com ou sem captura."
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        if peixe is not None and not isinstance(peixe, Peixe):
            raise TypeError("A captura deve ser um objeto Peixe.")
        # O menu entrega a classificação final; impedimos resultados contraditórios.
        if (score == 0) != (peixe is None):
            raise ValueError("A pontuação deve corresponder ao resultado da captura.")
        self._pontos += score
        self._tentativas += 1
        if isinstance(peixe, Peixe):
            self._inventario.append(peixe)

    def para_dict(self) -> dict[str, Any]:
        # Reutilizamos a serialização de Peixe para guardar cada objeto do inventário.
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
        # Mantemos o formato antigo do save: os totais históricos são preservados.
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
