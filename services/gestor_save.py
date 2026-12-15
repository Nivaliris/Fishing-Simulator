import json
from pathlib import Path
from typing import Any


class GestorSave:
    "Classe que lê e escreve o JSON sem conhecer a lógica do jogador ou das conquistas."

    def __init__(self, caminho: str | Path = "saves/progresso.json") -> None:
        self._caminho = Path(caminho)

    @property
    def caminho(self) -> Path:
        return self._caminho

    def carregar(self) -> dict[str, Any]:
        "Lê o JSON e propaga erros de leitura ou formato inválido."
        dados = json.loads(self._caminho.read_text(encoding="utf-8"))
        if not isinstance(dados, dict):
            raise ValueError("O ficheiro de save deve conter um objeto JSON.")
        return dados

    def guardar(self, dados: dict[str, Any]) -> None:
        "Substitui o save apenas depois de escrever o JSON temporário."
        if not isinstance(dados, dict):
            raise TypeError("Os dados a guardar devem ser um dicionário.")
        self._caminho.parent.mkdir(parents=True, exist_ok=True)
        # Escrevemos primeiro num ficheiro temporário para proteger o save anterior.
        temporario = self._caminho.with_name(f"{self._caminho.name}.tmp")
        try:
            temporario.write_text(
                json.dumps(dados, indent=4, ensure_ascii=False, allow_nan=False),
                encoding="utf-8",
            )
            temporario.replace(self._caminho)
        finally:
            # Removemos restos de uma gravação mesmo quando ocorre uma falha.
            temporario.unlink(missing_ok=True)
