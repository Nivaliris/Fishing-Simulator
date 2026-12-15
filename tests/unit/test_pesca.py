"Valida as regras de captura e a distribuição ponderada das espécies."

import random
from unittest.mock import patch

import pytest

from models.peixe import Peixe
from services.pesca import SistemaPesca


def test_score_zero() -> None:
    rng = random.Random(42)
    with patch.object(rng, "choices", wraps=rng.choices) as sortear:
        assert SistemaPesca(rng).capturar(0) is None
    sortear.assert_not_called()


@pytest.mark.parametrize("score", [-1, 50, 101])
def test_score_invalido(score: int) -> None:
    with pytest.raises(ValueError):
        SistemaPesca().capturar(score)


@pytest.mark.parametrize("score", [40, 70, 100])
def test_captura_garantida(score: int) -> None:
    for seed in range(20):
        pesca = SistemaPesca(random.Random(seed))
        for _ in range(30):
            assert isinstance(pesca.capturar(score), Peixe)


def test_captura_deterministica() -> None:
    pesca = SistemaPesca(random.Random(42))
    outra = SistemaPesca(random.Random(42))
    for _ in range(10):
        peixe = pesca.capturar(100)
        repetido = outra.capturar(100)
        assert isinstance(peixe, Peixe)
        assert isinstance(repetido, Peixe)
        assert peixe.para_dict() == repetido.para_dict()
        assert peixe is not repetido
    assert "Sardinha" in pesca.catalogo()


@pytest.mark.parametrize(
    "score,esperadas",
    [
        (40, [0.5962, 0.3049, 0.0906, 0.0078, 0.0005]),
        (70, [0.4709, 0.3210, 0.1604, 0.0395, 0.0082]),
        (100, [0.4048, 0.3095, 0.1905, 0.0714, 0.0238]),
    ],
)
def test_distribuicao_das_especies(score: int, esperadas: list[float]) -> None:
    rng = random.Random(42)
    with patch.object(rng, "choices", wraps=rng.choices) as sortear:
        assert isinstance(SistemaPesca(rng).capturar(score), Peixe)
    sortear.assert_called_once()
    pesos = sortear.call_args.kwargs["weights"]
    assert len(pesos) == 5
    assert all(peso > 0 for peso in pesos)
    assert [peso / sum(pesos) for peso in pesos] == pytest.approx(esperadas, abs=0.0001)


@pytest.mark.parametrize("score", [40, 70, 100])
def test_extremos_do_sorteio(score: int) -> None:
    rng = random.Random(42)
    pesca = SistemaPesca(rng)
    with patch.object(rng, "random", return_value=0.0):
        comum = pesca.capturar(score)
    with patch.object(rng, "random", return_value=0.99999):
        mitico = pesca.capturar(score)
    assert comum is not None and comum.nome == "Sardinha"
    assert mitico is not None and mitico.nome == "Espadarte"
    assert 0.1 <= comum.peso <= 0.4
    assert 20 <= mitico.peso <= 100
