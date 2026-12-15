"Parte B — objetos simulados para testar o terminal sem a parte A."


class PescaDemo:
    "Implementação simulada da pesca, usada pelo mesmo menu sem depender da Parte A."

    def capturar(self, score: int) -> str | None:
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        # Simula a captura, sem depender de sorteios ou da Factory real.
        return "Truta (simulada)" if score else None

    def catalogo(self) -> str:
        return "Catálogo de demonstração: Truta (simulada)."


class JogadorDemo:
    "Classe que simula o jogador e guarda o progresso temporário."

    def __init__(self) -> None:
        self._pontos = 0
        self._tentativas = 0
        self._capturas: list[str] = []

    @property
    def pontos(self) -> int:
        return self._pontos

    @property
    def capturas(self) -> int:
        return len(self._capturas)

    @property
    def tentativas(self) -> int:
        return self._tentativas

    def registar(self, score: int, peixe: object | None) -> None:
        if score not in (0, 40, 70, 100):
            raise ValueError("Pontuação inválida.")
        if (score == 0) != (peixe is None):
            raise ValueError("A pontuação deve corresponder ao resultado da captura.")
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
