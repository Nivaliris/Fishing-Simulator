from enum import Enum


class Raridade(Enum):
    "Enum que centraliza as raridades utilizadas pelos peixes e pelo catálogo."

    COMUM = "Comum"
    INCOMUM = "Incomum"
    RARO = "Raro"
    LENDARIO = "Lendário"
    MITICO = "Mítico"
