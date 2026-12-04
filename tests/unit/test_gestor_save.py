import json
import pytest

from services.gestor_save import GestorSave


def test_guardar_e_carregar_dados(tmp_path) -> None:
    caminho_save = tmp_path / "save.json"
    gestor = GestorSave(caminho_save)
    payload = {
        "jogador": {"nivel": 3, "vida": 85},
        "conquistas": {"primeira_vitoria": True},
    }

    gestor.guardar(payload)
    carregado = gestor.carregar()

    assert carregado == payload
    assert not (tmp_path / "save.json.tmp").exists()


def test_carregar_ficheiro_inexistente_levanta_erro(tmp_path) -> None:
    gestor = GestorSave(tmp_path / "nao_existe.json")

    with pytest.raises(FileNotFoundError):
        gestor.carregar()


def test_carregar_json_corrompido_levanta_erro(tmp_path) -> None:
    caminho_save = tmp_path / "corrompido.json"
    caminho_save.write_text("{json invalido", encoding="utf-8")
    gestor = GestorSave(caminho_save)

    with pytest.raises(json.JSONDecodeError):
        gestor.carregar()


def test_carregar_json_nao_dict_levanta_value_error(tmp_path) -> None:
    caminho_save = tmp_path / "lista.json"
    caminho_save.write_text('["nao", "e", "dicionario"]', encoding="utf-8")
    gestor = GestorSave(caminho_save)

    with pytest.raises(ValueError):
        gestor.carregar()


def test_guardar_tipo_invalido_levanta_type_error(tmp_path) -> None:
    gestor = GestorSave(tmp_path / "save.json")

    with pytest.raises(TypeError):
        gestor.guardar(["invalido"])  # type: ignore[arg-type]