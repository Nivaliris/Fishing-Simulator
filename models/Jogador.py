# Parte A — classe Jogador.

from Peixe import Peixe

class Jogador:
    def __init__(
        self,
        pNome: str
    ) -> None:
        self._nome = pNome
        self._pontosTotais: int = 0
        self._tentativas: int = 0
        self._inventario: list[Peixe] = []

    @property
    def nome(self) -> str:
        return self._nome
    @property
    def pontosTotais(self) -> int:
        return self._pontosTotais
    @property
    def tentativas(self) -> int:
        return self._tentativas
    @property
    def capturas(self) -> int:
        return len(self._inventario)

    def para_dict(self) -> dict:
        return {
            "nome": self._nome,
            "pontosTotais": self._pontosTotais,
            "tentativas": self._tentativas,
            "inventario": [
                peixe.para_dict()
                for peixe in self._inventario
            ],
        }

    @classmethod
    def de_dict(cls, dados: dict) -> "Jogador":
        jogador = cls(dados["nome"])
        jogador._pontosTotais = dados["pontosTotais"]
        jogador._tentativas = dados["tentativas"]
        jogador._inventario = [
            Peixe.de_dict(peixe)
            for peixe in dados["inventario"]
        ]
        return jogador

    def registar(self, score: int, peixe: Peixe | None) -> None:
        self._pontosTotais += score
        self._tentativas += 1

        if peixe is not None:
            self._inventario.append(peixe)

    def estatisticas(self) -> str:
        return (f"---- ESTATÍSTICAS ----\n"
                f"Nome: {self._nome}\n"
                f"Pontuação Total: {self._pontosTotais}\n"
                f"Jogadas: {self._tentativas}\n"
                f"Peixes Capturados: {self.capturas}\n\n")

    def inventario(self) -> str:
        if not self._inventario:
            return "Inventário Vazio"

        linhas = ["---- INVENTARIO ----"]
        largura_nome = max(len(peixe.nome) for peixe in self._inventario) + 2
        largura_raridade = (
                max(len(str(peixe.raridade.value)) for peixe in self._inventario) + 2
        )

        for peixe in self._inventario:
            raridade_str = str(peixe.raridade.value)
            linhas.append(
                f"{peixe.nome:<{largura_nome}}| {raridade_str:<{largura_raridade}}| {peixe.peso:.1f} kg"
            )

        total = len(self._inventario)
        palavra_peixe = "peixe" if total == 1 else "peixes"
        linhas.append("")
        linhas.append(f"Total: {total} {palavra_peixe}")

        return "\n".join(linhas)

    def catalogo(self, peixes_existentes: list[Peixe]) -> str:
        if not peixes_existentes:
            return "Catálogo Vazio"

        unicos: list[tuple[str, str]] = []
        vistos: set[str] = set()
        for peixe in peixes_existentes:
            if peixe.nome not in vistos:
                vistos.add(peixe.nome)
                unicos.append((peixe.nome, str(peixe.raridade.value)))

        largura_nome = max(len(nome) for nome, _ in unicos) + 2

        linhas = ["--- CATÁLOGO ---"]
        for nome, raridade_str in unicos:
            linhas.append(f"{nome:<{largura_nome}}| {raridade_str} ")

        return "\n".join(linhas)
