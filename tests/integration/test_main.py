"Parte B — integração do menu com os contratos e os minijogos."

from unittest.mock import Mock, patch

import pytest

from demo import JogadorDemo, PescaDemo
from main import FishingSimulator, main
from minijogos.minijogo import Minijogo


@pytest.mark.parametrize(
    "score,peixe,score_final,rotulo",
    [
        (100, "Truta", 100, "BOA!"),
        (70, "Truta", 70, "OK!"),
        (40, "Truta", 40, "MEH..."),
        (0, None, 0, "TENTASTE!"),
        (100, None, 0, "TENTASTE!"),
        (70, None, 0, "TENTASTE!"),
        (40, None, 0, "TENTASTE!"),
        (0, "Truta", 0, "TENTASTE!"),
    ],
)
def test_pescar(score, peixe, score_final, rotulo, capsys):
    pesca = Mock()
    jogador = JogadorDemo()
    desafio = Mock(spec=Minijogo)
    desafio.nome = "Teste"
    desafio.jogar.return_value = score
    pesca.capturar.return_value = peixe
    jogo = FishingSimulator(pesca, jogador, [desafio])
    with (
        patch("main.time.sleep") as espera,
        patch("main.random.randint", return_value=2),
    ):
        jogo.pescar()
    espera.assert_called_once_with(2)
    desafio.jogar.assert_called_once_with()
    pesca.capturar.assert_called_once_with(score)
    assert jogador.pontos == score_final
    assert jogador.tentativas == 1
    assert jogador.capturas == int(score_final > 0)
    saida = capsys.readouterr().out
    assert "MINIJOGO: Teste" in saida
    assert f"{rotulo} +{score_final} pontos" in saida
    assert ("Capturaste: Truta" if score_final else "O peixe escapou!") in saida


@pytest.mark.parametrize(
    "opcao,metodo,saida",
    [("2", "inventario", "Inventário"), ("3", "estatisticas", "Estatísticas")],
)
def test_menu_jogador(opcao, metodo, saida, capsys):
    jogador = Mock()
    getattr(jogador, metodo).return_value = saida + " de teste"
    with patch("builtins.input", side_effect=[opcao, "0"]):
        FishingSimulator(Mock(), jogador).executar()
    getattr(jogador, metodo).assert_called_once_with()
    assert saida + " de teste" in capsys.readouterr().out


def test_menu_catalogo(capsys):
    pesca = Mock()
    pesca.catalogo.return_value = "Catálogo de teste"
    with patch("builtins.input", side_effect=["4", "0"]):
        FishingSimulator(pesca, Mock()).executar()
    pesca.catalogo.assert_called_once_with()
    assert "Catálogo de teste" in capsys.readouterr().out


@pytest.mark.parametrize("opcao", ["", "abc", "6", "-1"])
def test_opcao_invalida(opcao, capsys):
    with patch("builtins.input", side_effect=[opcao, " 0 "]):
        FishingSimulator(Mock(), Mock()).executar()
    saida = capsys.readouterr().out
    assert "Opção inválida." in saida
    assert "Até à próxima!" in saida


def test_menu_pescar():
    jogo = FishingSimulator(Mock(), Mock())
    with patch.object(jogo, "pescar") as pescar:
        with patch("builtins.input", side_effect=["1", "0"]):
            jogo.executar()
    pescar.assert_called_once_with()


def test_lista_vazia():
    with pytest.raises(ValueError):
        FishingSimulator(Mock(), Mock(), [])


def test_demo_acumula_pontos_e_capturas():
    jogador = JogadorDemo()
    pesca = PescaDemo()
    assert jogador.inventario() == "Inventário vazio."
    jogador.registar(100, pesca.capturar(100))
    jogador.registar(0, pesca.capturar(0))
    assert jogador.inventario() == "01. Truta (simulada)\nTotal de peixes: 1"
    assert jogador.estatisticas() == "Pontos: 100\nTentativas: 2\nCapturas: 1"
    assert "Truta" in pesca.catalogo()


def test_main_demo(capsys):
    with patch("sys.argv", ["main.py", "--demo"]):
        with patch("builtins.input", return_value="0"):
            main()
    assert "Modo de demonstração" in capsys.readouterr().out


@pytest.mark.parametrize("erro", [EOFError, KeyboardInterrupt])
def test_interrupcao(erro, capsys):
    with patch("sys.argv", ["main.py", "--demo"]):
        with patch("builtins.input", side_effect=erro):
            main()
    assert "Jogo terminado." in capsys.readouterr().out


@pytest.mark.parametrize("opcao", ["m", "M", " M "])
def test_menu_a_pedido(opcao, capsys):
    with patch("builtins.input", side_effect=["2", "3", opcao, "0"]):
        FishingSimulator(PescaDemo(), JogadorDemo()).executar()
    saida = capsys.readouterr().out
    assert saida.count("FISHING SIMULATOR") == 2
    assert "INVENTÁRIO" in saida
    assert "ESTATÍSTICAS" in saida


def test_menu_nao_repete(capsys):
    with patch("builtins.input", side_effect=["2", "3", "4", "x", "0"]):
        FishingSimulator(PescaDemo(), JogadorDemo()).executar()
    saida = capsys.readouterr().out
    assert saida.count("FISHING SIMULATOR") == 1
    assert "CATÁLOGO" in saida


def test_menu_conquistas(capsys):
    with patch("builtins.input", side_effect=["5", "0"]):
        FishingSimulator(PescaDemo(), JogadorDemo()).executar()
    saida = capsys.readouterr().out
    assert "[5] Conquistas" in saida
    assert "Conquistas: 0/8" in saida
    assert saida.count("FISHING SIMULATOR") == 1


@pytest.mark.parametrize("score,capturou", [(100, True), (100, False), (0, False)])
def test_pesca_atualiza_conquistas(score, capturou, capsys):
    pesca = Mock()
    pesca.capturar.return_value = "Truta" if capturou else None
    desafio = Mock(spec=Minijogo)
    desafio.nome = "Teste"
    desafio.jogar.return_value = score
    jogo = FishingSimulator(pesca, JogadorDemo(), [desafio])
    with patch("main.time.sleep"):
        with patch("builtins.input", side_effect=["1", "5", "0"]):
            jogo.executar()
    saida = capsys.readouterr().out
    assert ("CONQUISTA DESBLOQUEADA: First Catch" in saida) == capturou
    assert ("CONQUISTA DESBLOQUEADA: Perfect Catch" in saida) == (
        score == 100 and capturou
    )
    assert f"Pontos: {score if capturou else 0}" in saida
    assert f"Capturas: {int(capturou)}" in saida


def test_demo_score_invalido():
    jogador = JogadorDemo()
    with pytest.raises(ValueError):
        jogador.registar(50, None)
    assert jogador.pontos == jogador.tentativas == jogador.capturas == 0


@pytest.mark.parametrize("score,peixe", [(100, None), (0, "Truta")])
def test_demo_rejeita_resultado_incoerente(score, peixe):
    jogador = JogadorDemo()
    with pytest.raises(ValueError):
        jogador.registar(score, peixe)
    assert jogador.pontos == jogador.tentativas == jogador.capturas == 0


def test_pesca_demo_score_invalido():
    with pytest.raises(ValueError):
        PescaDemo().capturar(50)
