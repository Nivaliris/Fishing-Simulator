# Parte A — classe Peixe.

from Raridades import PEIXE_RARIDADES


class Peixe:
    def __init__(
        self,
        pNome:str,
        pChance:float,
        pPeso:float,
    ):
        self._nome = pNome
        self._chance = pChance
        self._peso = pPeso

    def para_dict(self) -> dict:
        return {
            "nome":self._nome,
            "chance":self._chance,
            "peso":self._peso,
        }

    @classmethod
    def de_dict(cls, dados: dict):
        return cls(
            dados["nome"],
            dados["chance"],
            dados["peso"],
        )

    @property
    def nome(self) -> str: return self._nome
    @property
    def chance(self) -> float: return self._chance
    @property
    def peso(self) -> float: return self._peso

    @property
    def raridade(self) -> PEIXE_RARIDADES:
        if self._chance >= 80:
            return PEIXE_RARIDADES.COMUM
        elif self._chance >= 50:
            return PEIXE_RARIDADES.INCOMUM
        elif self._chance >= 30:
            return PEIXE_RARIDADES.RARO
        elif self._chance >= 10:
            return PEIXE_RARIDADES.LENDARIO
        else:
            return PEIXE_RARIDADES.MITICO

    def __str__(self):
        return f"Nome:{self._nome} | Chance:{self.raridade.value} | Peso{self._peso}KG"