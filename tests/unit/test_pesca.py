import random

import pytest

from models.peixe import Peixe
from services.pesca import SistemaPesca


def test_score_zero() -> None:
    assert SistemaPesca().capturar(0) is None


def test_score_invalido() -> None:
    with pytest.raises(ValueError):
        SistemaPesca().capturar(50)


def test_captura_deterministica() -> None:
    pesca = SistemaPesca(random.Random(42))
    peixe = pesca.capturar(100)
    assert isinstance(peixe, Peixe)
    assert peixe.nome == "Sardinha"
    assert peixe.chance == 85
    assert "Sardinha" in pesca.catalogo()


def test_resultado_influencia_captura() -> None:
    boas = SistemaPesca(random.Random(9))
    fracas = SistemaPesca(random.Random(9))
    assert sum(boas.capturar(100) is not None for _ in range(1000)) > sum(
        fracas.capturar(40) is not None for _ in range(1000)
    )
