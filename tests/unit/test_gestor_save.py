import json
from pathlib import Path

import pytest

from models.jogador import Jogador
from models.peixe import Peixe
from services.gestor_save import GestorSave


def test_guardar_e_carregar_dados(tmp_path: Path) -> None:
    gestor = GestorSave(tmp_path / "saves" / "save.json")
    jogador = Jogador("Íris")
    jogador.registar(100, Peixe("Sardinha", 85, 0.3))
    dados = {"jogador": jogador.para_dict(), "conquistas": {}}
    gestor.guardar(dados)
    assert gestor.carregar() == dados
    assert Jogador.de_dict(gestor.carregar()["jogador"]).capturas == 1
    assert not gestor.caminho.with_name("save.json.tmp").exists()


def test_ficheiro_inexistente(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        GestorSave(tmp_path / "save.json").carregar()


def test_json_corrompido(tmp_path: Path) -> None:
    gestor = GestorSave(tmp_path / "save.json")
    gestor.caminho.write_text("{json invalido", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        gestor.carregar()


def test_json_nao_dict(tmp_path: Path) -> None:
    gestor = GestorSave(tmp_path / "save.json")
    gestor.caminho.write_text("[]", encoding="utf-8")
    with pytest.raises(ValueError):
        gestor.carregar()


def test_dados_invalidos(tmp_path: Path) -> None:
    gestor = GestorSave(tmp_path / "save.json")
    with pytest.raises(TypeError):
        gestor.guardar([])  # type: ignore[arg-type]


def test_falha_preserva_save_anterior(tmp_path: Path) -> None:
    gestor = GestorSave(tmp_path / "save.json")
    gestor.guardar({"pontos": 100})
    with pytest.raises(TypeError):
        gestor.guardar({"invalido": object()})
    assert gestor.carregar() == {"pontos": 100}
