# Parte A — classe Peixe.

from abc import ABC

class Peixe(ABC):
    mName:str
    mRarity:str
    mWeight:float|int
    def __init__(
        self,
        pName:str,
        pRarity:str,
        pWeight:float|int,
    ):
        self.mName = pName
        self.mRarity = pRarity
        self.mWeight = pWeight

    def __str__(self):
        return f"Name:{self.mName} | Rarity:{self.mRarity} | Weight{self.mWeight}"