# Parte A — classe Jogador.

from abc import ABC, abstractmethod

class Jogador(ABC):
    mName_player:str
    mTotalPoints:int
    def __init__(
            self,
            pName_player:str,
            pTotalPoints:int
    ):
        self.mName_player = pName_player
        self.mTotalPoints = pTotalPoints

        self._myDict = {
            "Name": self.mName_player,
            "Capturas": 0,
            "Pontos": 0,
            "Fishs": {
                "Sardinha": 0,
                "Carpa": 0,
                "Truta": 0,
                "Salmão": 0,
                "Atum": 0,
                "Espadarte": 0
            },
            "Conquistas": {
                "Conquista1": False,
                "Conquista2": False,
                "Conquista3": False,
                "Conquista4": False,
                "Conquista5": False,
                "Conquista6": False,
                "Conquista7": False,
                "Conquista8": False,
            }
        }


