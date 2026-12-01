"Parte B — objetos simulados para testar o terminal sem a parte A."


class PescaDemo:
    """Classe que simula a pesca para testar o jogo sem a parte A."""

    def capturar(self, score: int) -> str | None:
        # Resultado fixo para demonstração; não define probabilidades reais.
        return "Truta (simulada)" if score else None

    def catalogo(self) -> str:
        return "Catálogo de demonstração: Truta (simulada)."


class JogadorDemo:
    "Classe que simula o jogador e guarda o progresso temporário."

    def __init__(self) -> None:
        self._pontos = 0
        self._tentativas = 0
        self._capturas: list[str] = []

    def registar(self, score: int, peixe: object | None) -> None:
        self._tentativas += 1
        self._pontos += score
        if peixe is not None:
            self._capturas.append(str(peixe))

    def inventario(self) -> str:
        if not self._capturas:
            return "Inventário vazio."
        lista = "\n".join(
            f"{i:02d}. {peixe}" for i, peixe in enumerate(self._capturas, 1)
        )
        return lista + f"\nTotal de peixes: {len(self._capturas)}"

    def estatisticas(self) -> str:
        return (
            f"Pontos: {self._pontos}\nTentativas: {self._tentativas}\n"
            f"Capturas: {len(self._capturas)}"
        )
