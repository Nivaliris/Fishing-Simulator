import pytest

from models.jogador import Jogador
from models.peixe import Peixe


def test_registar_e_reconstruir() -> None:
    jogador = Jogador("Íris")
    jogador.registar(0, None)
    jogador.registar(100, Peixe("Sardinha", 85, 0.3))
    assert jogador.pontos == 100
    assert jogador.tentativas == 2
    assert jogador.capturas == 1
    recuperado = Jogador.de_dict(jogador.para_dict())
    assert recuperado.para_dict() == jogador.para_dict()
    assert "Sardinha" in recuperado.inventario()
    assert "100" in recuperado.estatisticas()


def test_jogador_vazio() -> None:
    jogador = Jogador()
    assert jogador.pontos == jogador.tentativas == jogador.capturas == 0
    assert "vazio" in jogador.inventario()


def test_registo_invalido_nao_altera_estado() -> None:
    jogador = Jogador()
    with pytest.raises(ValueError):
        jogador.registar(10, None)
    with pytest.raises(TypeError):
        jogador.registar(100, "peixe")
    assert jogador.tentativas == 0


@pytest.mark.parametrize("score", [40, 70, 100])
def test_sem_captura_nao_pode_registar_pontos(score: int) -> None:
    jogador = Jogador()
    with pytest.raises(ValueError):
        jogador.registar(score, None)
    assert jogador.pontos == jogador.tentativas == jogador.capturas == 0


def test_captura_sem_pontos_invalida() -> None:
    jogador = Jogador()
    with pytest.raises(ValueError):
        jogador.registar(0, Peixe("Sardinha", 85, 0.3))
    assert jogador.pontos == jogador.tentativas == jogador.capturas == 0


def test_progresso_historico_preservado() -> None:
    # Os saves antigos podem conter pontos que foram ganhos sem captura.
    dados = {"nome": "Íris", "pontos": 70, "tentativas": 1, "inventario": []}
    jogador = Jogador.de_dict(dados)
    assert jogador.para_dict() == dados
