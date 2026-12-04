# Parte A — classe Peixe.

class Peixe:
    def __init__(
        self,
        pNome:str,
        pRaridade:str,
        pPeso:float|int,
    ):
        self._nome = pNome
        self._raridade = pRaridade
        self._peso = pPeso

    @property
    def Nome(self) -> str: return self._nome
    @property
    def Raridade(self) -> str: return self._raridade
    @property
    def Peso(self) -> float|int: return self._peso

    def __str__(self):
        return f"Name:{self._nome} | Rarity:{self._raridade} | Weight{self._peso}KG"

    def catalogo(self):
        pass