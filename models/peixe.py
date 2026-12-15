from typing import Any

from models.raridade import Raridade


class Peixe:
    "Representa cada peixe capturado, com os seus dados e a respetiva raridade."

    def __init__(self, nome: str, chance: float, peso: float) -> None:
        # Validamos os atributos antes de criar um objeto que pode ser guardado.
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do peixe não pode estar vazio.")
        if not 0 <= chance <= 100:
            raise ValueError("O índice de frequência deve estar entre 0 e 100.")
        if not 0 < peso < float("inf"):
            raise ValueError("O peso deve ser positivo e finito.")
        self._nome = nome.strip()
        self._chance = float(chance)
        self._peso = float(peso)

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def chance(self) -> float:
        return self._chance

    @property
    def peso(self) -> float:
        return self._peso

    @property
    def raridade(self) -> Raridade:
        # A raridade deriva do índice base, sem guardar informação duplicada.
        if self._chance >= 80:
            return Raridade.COMUM
        elif self._chance >= 50:
            return Raridade.INCOMUM
        elif self._chance >= 30:
            return Raridade.RARO
        elif self._chance >= 10:
            return Raridade.LENDARIO
        return Raridade.MITICO

    def para_dict(self) -> dict[str, Any]:
        # A chave chance mantém-se para preservar o formato dos saves anteriores.
        return {"nome": self.nome, "chance": self.chance, "peso": self.peso}

    @classmethod
    def de_dict(cls, dados: dict[str, Any]) -> "Peixe":
        # Reconstruímos o objeto através do construtor e das mesmas validações.
        return cls(dados["nome"], dados["chance"], dados["peso"])

    def __str__(self) -> str:
        return (
            f"Nome: {self.nome} | "
            f"Raridade: {self.raridade.value} | Peso: {self.peso:.2f} kg"
        )
