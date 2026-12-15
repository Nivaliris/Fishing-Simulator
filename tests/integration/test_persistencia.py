"Integração real de jogador, pesca, conquistas, menu e ficheiro JSON."

import json
import random
import subprocess
import sys
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest

from main import FishingSimulator, main
from minijogos.minijogo import Minijogo
from minijogos.sequencia import Sequencia
from models.jogador import Jogador
from services.gestor_save import GestorSave
from services.pesca import SistemaPesca
from utils.sessao import Sessao


class DesafioFixo(Minijogo):
    "Executa um resultado conhecido para isolar o relógio nos testes."

    def __init__(self, score: int) -> None:
        super().__init__("Desafio de teste")
        self._score = score

    def jogar(self) -> int:
        return self._score


def jogar(sessao: Sessao, score: int, seed: int = 42) -> None:
    jogo = FishingSimulator(
        SistemaPesca(random.Random(seed)),
        sessao.jogador,
        [DesafioFixo(score)],
        conquistas=sessao.conquistas,
        guardar=sessao.guardar,
    )
    with patch("main.time.sleep"):
        jogo.pescar()


def test_captura_real_e_reabertura(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    gestor = GestorSave(tmp_path / "save.json")
    sessao = Sessao(Jogador("Íris"), gestor)
    sessao.guardar()
    jogar(sessao, 100)
    jogar(sessao, 100)
    assert sessao.jogador.capturas == 2
    assert sessao.jogador.pontos == 200
    assert sessao.jogador.tentativas == 2
    dados = gestor.carregar()
    assert dados["versao"] == 1
    assert dados["conquistas"] == {
        "ultimo_score": 100,
        "sequencia": 2,
        "desbloqueadas": ["First Catch", "Perfect Catch"],
    }
    assert dados["jogador"]["inventario"][0]["nome"] == "Carapau"
    capsys.readouterr()
    recuperada = Sessao.carregar(gestor)
    assert capsys.readouterr().out == ""
    assert recuperada.jogador.para_dict() == sessao.jogador.para_dict()
    assert recuperada.conquistas.para_dict() == sessao.conquistas.para_dict()
    jogar(recuperada, 100)
    saida = capsys.readouterr().out
    assert "CONQUISTA DESBLOQUEADA: On Fire" in saida
    assert "CONQUISTA DESBLOQUEADA: First Catch" not in saida
    assert "CONQUISTA DESBLOQUEADA: Perfect Catch" not in saida
    assert recuperada.jogador.pontos == 300
    assert gestor.carregar()["conquistas"]["sequencia"] == 3
    jogar(recuperada, 0)
    final = Sessao.carregar(gestor)
    assert final.jogador.pontos == 300
    assert final.jogador.tentativas == 4
    assert final.jogador.capturas == 3
    assert final.conquistas.para_dict()["sequencia"] == 0
    assert "On Fire" in final.conquistas.para_dict()["desbloqueadas"]


@pytest.mark.parametrize("score", [0, 40, 70, 100])
def test_resultado_final_guardado(tmp_path: Path, score: int):
    gestor = GestorSave(tmp_path / "save.json")
    sessao = Sessao(Jogador("Íris"), gestor)
    # Uma resposta correta garante captura, mesmo com uma seed antes desfavorável.
    jogar(sessao, score, seed=0)
    final = Sessao.carregar(gestor)
    assert (
        final.jogador.pontos,
        final.jogador.tentativas,
        final.jogador.capturas,
    ) == (score, 1, int(score > 0))
    esperadas = ["First Catch"] if score else []
    if score == 100:
        esperadas.append("Perfect Catch")
    assert final.conquistas.para_dict()["desbloqueadas"] == esperadas


def test_oito_conquistas_persistidas(tmp_path: Path):
    gestor = GestorSave(tmp_path / "save.json")
    sessao = Sessao(Jogador("Íris"), gestor)
    for _ in range(25):
        jogar(sessao, 100)
    dados = gestor.carregar()
    assert len(dados["conquistas"]["desbloqueadas"]) == 8
    recuperada = Sessao.carregar(gestor)
    assert recuperada.jogador.capturas == 25
    assert recuperada.jogador.pontos == 2500
    assert recuperada.conquistas.para_dict() == dados["conquistas"]


def test_main_novo_jogo_e_reabertura(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    caminho = tmp_path / "saves" / "progresso.json"
    with patch("builtins.input", side_effect=[" ", "Íris", "3", "4", "5", "0"]):
        assert main(["--save", str(caminho)]) == 0
    saida = capsys.readouterr().out
    assert "O nome não pode estar vazio." in saida
    assert "Bem-vindo, Íris!" in saida
    assert "Nome: Íris" in saida
    assert "Sardinha" in saida
    assert "Conquistas: 0/8" in saida
    assert caminho.is_file()
    with patch("builtins.input", side_effect=["2", "0"]) as entrada:
        assert main(["--save", str(caminho)]) == 0
    assert entrada.call_count == 2
    assert "Bem-vindo de volta, Íris!" in capsys.readouterr().out
    assert GestorSave(caminho).carregar()["jogador"]["nome"] == "Íris"


@pytest.mark.parametrize(
    "conteudo",
    ["{inválido", "[]", '{"versao": 2}', '{"versao": 1}', '{"versao": true}'],
)
def test_save_invalido_nao_substituido(tmp_path: Path, conteudo: str, capsys):
    caminho = tmp_path / "save.json"
    caminho.write_text(conteudo, encoding="utf-8")
    original = caminho.read_bytes()
    with patch("builtins.input") as entrada:
        assert main(["--save", str(caminho)]) == 1
    entrada.assert_not_called()
    assert caminho.read_bytes() == original
    assert "Nenhum progresso existente foi substituído" in capsys.readouterr().out


@pytest.mark.parametrize(
    "alteracao",
    [
        {"ultimo_score": 50},
        {"ultimo_score": True},
        {"sequencia": -1},
        {"sequencia": 3},
        {"sequencia": True},
        {"ultimo_score": 70, "sequencia": 1},
        {"desbloqueadas": ["desconhecida"]},
        {"desbloqueadas": ["First Catch", "First Catch"]},
        {"desbloqueadas": []},
        {"desbloqueadas": [5]},
        {"desbloqueadas": "First Catch"},
    ],
)
def test_historico_invalido(tmp_path: Path, alteracao: dict[str, Any]):
    gestor = GestorSave(tmp_path / "save.json")
    sessao = Sessao(Jogador("Íris"), gestor)
    jogar(sessao, 100)
    dados = gestor.carregar()
    dados["conquistas"].update(alteracao)
    gestor.guardar(dados)
    with pytest.raises(ValueError):
        Sessao.carregar(gestor)
    assert gestor.carregar() == dados


def test_demo_nao_altera_save_real(tmp_path: Path):
    gestor = GestorSave(tmp_path / "save.json")
    Sessao(Jogador("Íris"), gestor).guardar()
    original = gestor.caminho.read_bytes()
    with patch("builtins.input", side_effect=["3", "5", "0"]):
        assert main(["--demo", "--save", str(gestor.caminho)]) == 0
    assert gestor.caminho.read_bytes() == original
    caminho = tmp_path / "nao_criar.json"
    with patch("builtins.input", return_value="0"):
        assert main(["--demo", "--save", str(caminho)]) == 0
    assert not caminho.exists()


@pytest.mark.parametrize("erro", [EOFError, KeyboardInterrupt])
def test_interrupcao_antes_de_criar_jogador(tmp_path: Path, erro: type[BaseException]):
    caminho = tmp_path / "save.json"
    with patch("builtins.input", side_effect=erro):
        assert main(["--save", str(caminho)]) == 0
    assert not caminho.exists()


def test_falha_gravacao_preserva_save(tmp_path: Path, capsys):
    gestor = GestorSave(tmp_path / "save.json")
    sessao = Sessao(Jogador("Íris"), gestor)
    sessao.guardar()
    original = gestor.caminho.read_bytes()
    with (
        patch("main.time.sleep"),
        patch("main.random.choice", return_value=DesafioFixo(100)),
        patch("builtins.input", side_effect=["1", "0"]),
        patch.object(Path, "replace", side_effect=PermissionError("sem acesso")),
    ):
        assert main(["--save", str(gestor.caminho)]) == 1
    assert "Não foi possível guardar" in capsys.readouterr().out
    assert gestor.caminho.read_bytes() == original
    assert not gestor.caminho.with_name("save.json.tmp").exists()


def test_cli_real_processo_independente(tmp_path: Path):
    caminho = tmp_path / "save.json"
    raiz = Path(__file__).resolve().parents[2]
    comando = [sys.executable, str(raiz / "main.py"), "--save", str(caminho)]
    primeira = subprocess.run(
        comando,
        input="Íris\n3\n4\n5\n0\n",
        capture_output=True,
        text=True,
        cwd=raiz,
        timeout=10,
        check=True,
    )
    assert "Bem-vindo, Íris!" in primeira.stdout
    segunda = subprocess.run(
        comando,
        input="3\n0\n",
        capture_output=True,
        text=True,
        cwd=raiz,
        timeout=10,
        check=True,
    )
    assert "Bem-vindo de volta, Íris!" in segunda.stdout
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    assert dados["jogador"]["nome"] == "Íris"
    assert dados["jogador"]["tentativas"] == 0


def test_minijogo_real_ate_ao_save(tmp_path: Path, capsys):
    gestor = GestorSave(tmp_path / "save.json")
    sessao = Sessao(Jogador("Íris"), gestor)
    jogo = FishingSimulator(
        SistemaPesca(random.Random(42)),
        sessao.jogador,
        [Sequencia()],
        conquistas=sessao.conquistas,
        guardar=sessao.guardar,
    )
    with (
        patch("main.time.sleep"),
        patch("main.random.randint", side_effect=[2, 0, 1, 2, 3, 4]),
        patch("minijogos.sequencia.time.monotonic", side_effect=[0, 2]),
        patch("builtins.input", side_effect=["1", "01234", "2", "3", "4", "5", "0"]),
    ):
        jogo.executar()
    dados = gestor.carregar()
    assert dados["jogador"]["pontos"] == 100
    assert dados["jogador"]["tentativas"] == 1
    assert dados["jogador"]["inventario"][0]["nome"] == "Carapau"
    assert dados["conquistas"]["desbloqueadas"] == ["First Catch", "Perfect Catch"]
    texto = capsys.readouterr().out
    assert "MINIJOGO: Sequência" in texto
    assert "BOA! +100 pontos" in texto
    assert "Capturaste:" in texto
    assert "Conquistas: 2/8" in texto


def test_interrupcao_durante_minijogo_nao_regista_tentativa(tmp_path: Path):
    gestor = GestorSave(tmp_path / "save.json")
    Sessao(Jogador("Íris"), gestor).guardar()
    original = gestor.caminho.read_bytes()
    with (
        patch("main.time.sleep"),
        patch("minijogos.sequencia.Sequencia.jogar", side_effect=KeyboardInterrupt),
        patch("main.random.choice", side_effect=lambda jogos: jogos[0]),
        patch("builtins.input", return_value="1"),
    ):
        assert main(["--save", str(gestor.caminho)]) == 0
    assert gestor.caminho.read_bytes() == original


@pytest.mark.parametrize("chave", ["jogador", "conquistas"])
def test_estrutura_invalida(tmp_path: Path, chave: str):
    gestor = GestorSave(tmp_path / "save.json")
    Sessao(Jogador("Íris"), gestor).guardar()
    dados = gestor.carregar()
    dados[chave] = []
    gestor.guardar(dados)
    with pytest.raises(ValueError, match="Estrutura de save inválida"):
        Sessao.carregar(gestor)


@pytest.mark.parametrize(
    "nome", ["First Catch", "Perfect Catch", "On Fire", "Unstoppable"]
)
def test_desbloqueio_impossivel(tmp_path: Path, nome: str):
    gestor = GestorSave(tmp_path / "save.json")
    Sessao(Jogador("Íris"), gestor).guardar()
    dados = gestor.carregar()
    dados["conquistas"]["desbloqueadas"] = [nome]
    gestor.guardar(dados)
    with pytest.raises(ValueError, match="Desbloqueio incompatível"):
        Sessao.carregar(gestor)


def test_demo_sem_modulos_reais(tmp_path: Path):
    raiz = Path(__file__).resolve().parents[2]
    codigo = (
        f"import sys; sys.path.insert(0, {str(raiz)!r}); "
        'sys.modules["models"] = None; sys.modules["services"] = None; '
        'from main import main; raise SystemExit(main(["--demo"]))'
    )
    resultado = subprocess.run(
        [sys.executable, "-c", codigo],
        input="0\n",
        capture_output=True,
        text=True,
        cwd=tmp_path,
        timeout=10,
        check=True,
    )
    assert "Modo de demonstração" in resultado.stdout
    assert not (tmp_path / "saves").exists()


def test_cli_caminho_padrao(tmp_path: Path):
    raiz = Path(__file__).resolve().parents[2]
    resultado = subprocess.run(
        [sys.executable, str(raiz / "main.py")],
        input="Íris\n0\n",
        capture_output=True,
        text=True,
        cwd=tmp_path,
        timeout=10,
        check=True,
    )
    assert "Bem-vindo, Íris!" in resultado.stdout
    assert (tmp_path / "saves" / "progresso.json").is_file()
