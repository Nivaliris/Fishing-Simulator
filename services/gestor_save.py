import json
from pathlib import Path
from typing import Any


class GestorSave:
    """Responsável apenas pela leitura e escrita de dados de save em JSON."""


    def __init__(
            self,
             caminho: str | Path="saves/progresso.json"
    ) -> None:
        self._caminho = Path(caminho)

    @property
    def caminho(self) -> Path:
        return self._caminho

    def carregar(self) -> dict[str, Any]:
        """Lê e devolve os dados do ficheiro JSON.

        Propaga exceções em caso de erro de leitura, formato inválido ou
        ficheiro inexistente para evitar perdas silenciosas de progresso.
        """
        conteudo = self._caminho.read_text(encoding="utf-8")
        dados = json.loads(conteudo)

        if not isinstance(dados, dict):
            raise ValueError(
                f"O ficheiro de save '{self._caminho}' deve conter um objeto JSON."
            )

        return dados

    def guardar(self, dados: dict[str, Any]) -> None:
        """Guarda os dados recebidos no ficheiro JSON com escrita atómica."""
        if not isinstance(dados, dict):
            raise TypeError("Os dados a guardar devem ser um dicionário.")

        self._caminho.parent.mkdir(parents=True, exist_ok=True)
        ficheiro_temporario = self._caminho.with_name(f"{self._caminho.name}.tmp")

        try:
            ficheiro_temporario.write_text(
                json.dumps(dados, indent=4, ensure_ascii=False),
                encoding="utf-8",
            )
            ficheiro_temporario.replace(self._caminho)
        except Exception:
            if ficheiro_temporario.exists():
                ficheiro_temporario.unlink()
            raise