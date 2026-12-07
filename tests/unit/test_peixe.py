import pytest

from models.peixe import Peixe
from models.raridade import Raridade


@pytest.mark.parametrize(
    ("chance", "raridade"),
    [
        (100, Raridade.COMUM),
        (80, Raridade.COMUM),
        (79.9, Raridade.INCOMUM),
        (50, Raridade.INCOMUM),
        (30, Raridade.RARO),
        (10, Raridade.LENDARIO),
        (0, Raridade.MITICO),
    ],
)
def test_raridade(chance: float, raridade: Raridade) -> None:
    assert Peixe("Peixe", chance, 1).raridade == raridade


@pytest.mark.parametrize("chance", [-1, 101, float("nan")])
def test_chance_invalida(chance: float) -> None:
    with pytest.raises(ValueError):
        Peixe("Peixe", chance, 1)


def test_serializacao_peixe() -> None:
    peixe = Peixe("Sardinha", 85, 0.3)
    assert Peixe.de_dict(peixe.para_dict()).para_dict() == peixe.para_dict()
    assert "Comum" in str(peixe)
