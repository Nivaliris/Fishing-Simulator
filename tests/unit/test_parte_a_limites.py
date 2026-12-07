"""Testes adicionais da Parte A, sem alterar a sua implementação."""

import random
from typing import Any

import pytest

from models.jogador import Jogador
from models.peixe import Peixe
from services.peixe_factory import PeixeFactory
from services.pesca import SistemaPesca


@pytest.mark.parametrize("nome", ["", " ", None, 12])
def test_nome_invalido(nome: Any) -> None:
    with pytest.raises(ValueError):
        Jogador(nome)
    with pytest.raises(ValueError):
        Peixe(nome, 50, 1)


@pytest.mark.parametrize("peso", [0, -1, float("nan"), float("inf")])
def test_peso_invalido(peso: float) -> None:
    with pytest.raises(ValueError):
        Peixe("Sardinha", 80, peso)


@pytest.mark.parametrize(
    "alteracao",
    [
        {"pontos": True},
        {"tentativas": "1"},
        {"inventario": {}},
        {"tentativas": -1},
        {"pontos": -1},
        {"pontos": 101, "tentativas": 1},
        {"inventario": [{"nome": "Sardinha", "chance": 85, "peso": 0.3}]},
    ],
)
def test_jogador_save_invalido(alteracao: dict[str, Any]) -> None:
    dados = Jogador("Íris").para_dict()
    dados.update(alteracao)
    with pytest.raises(ValueError):
        Jogador.de_dict(dados)


def test_factory_especies_e_pesos() -> None:
    factory = PeixeFactory(random.Random(42))
    catalogo = factory.catalogo()
    assert len({peixe.nome for peixe in catalogo}) == 5
    assert {peixe.raridade.value for peixe in catalogo} == {
        "Comum",
        "Incomum",
        "Raro",
        "Lendário",
        "Mítico",
    }
    for especie in catalogo:
        primeiro = factory.criar(especie.nome)
        segundo = factory.criar(especie.nome)
        assert primeiro is not segundo
        assert primeiro.chance == segundo.chance == especie.chance
        assert primeiro.raridade == segundo.raridade == especie.raridade
        assert primeiro.peso >= especie.peso
        assert segundo.peso >= especie.peso
    with pytest.raises(ValueError):
        factory.criar("Desconhecido")


def test_catalogo_independente_da_captura() -> None:
    pesca = SistemaPesca(random.Random(42))
    antes = pesca.catalogo()
    for score in (0, 40, 70, 100):
        peixe = pesca.capturar(score)
        if peixe is not None:
            assert peixe.nome in antes
    assert pesca.catalogo() == antes


def test_inventario_independente_apos_reconstrucao() -> None:
    jogador = Jogador("Íris")
    jogador.registar(100, Peixe("Sardinha", 85, 0.3))
    outro = Jogador.de_dict(jogador.para_dict())
    outro.registar(70, Peixe("Sardinha", 85, 0.2))
    assert jogador.capturas == 1
    assert outro.capturas == 2
    assert "0.30 kg" in outro.inventario()
    assert "0.20 kg" in outro.inventario()
