import random

import pytest

from services.peixe_factory import PeixeFactory


def test_factory_cria_objetos_independentes() -> None:
    factory = PeixeFactory(random.Random(1))
    primeiro = factory.criar("Sardinha")
    segundo = factory.criar("Sardinha")
    assert primeiro is not segundo
    assert primeiro.chance == segundo.chance == 85
    assert 0.1 <= primeiro.peso <= 0.4
    assert len(factory.catalogo()) == 5
    with pytest.raises(ValueError):
        factory.criar("Desconhecido")
