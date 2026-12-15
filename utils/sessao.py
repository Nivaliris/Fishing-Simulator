"Parte B — integração do jogador e das conquistas com a persistência."

from achievements.gestor_conquistas import GestorConquistas
from models.jogador import Jogador
from services.gestor_save import GestorSave


class Sessao:
    "Classe que reúne o jogador e as conquistas e delega a gravação no GestorSave."

    VERSAO = 1

    def __init__(
        self,
        jogador: Jogador,
        gestor_save: GestorSave,
        conquistas: GestorConquistas | None = None,
    ) -> None:
        self._jogador = jogador
        self._gestor_save = gestor_save
        self._conquistas = (
            GestorConquistas(jogador) if conquistas is None else conquistas
        )

    @property
    def jogador(self) -> Jogador:
        return self._jogador

    @property
    def conquistas(self) -> GestorConquistas:
        return self._conquistas

    def guardar(self) -> None:
        "Guarda ambos os componentes numa única operação atómica."
        # Guardamos os dois componentes juntos para manter o progresso consistente.
        self._gestor_save.guardar(
            {
                "versao": self.VERSAO,
                "jogador": self._jogador.para_dict(),
                "conquistas": self._conquistas.para_dict(),
            }
        )

    @classmethod
    def carregar(cls, gestor_save: GestorSave) -> "Sessao":
        "Reconstrói os componentes sem modificar o ficheiro original."
        dados = gestor_save.carregar()
        if type(dados.get("versao")) is not int or dados["versao"] != cls.VERSAO:
            raise ValueError("Versão de save não suportada.")
        jogador_dados = dados["jogador"]
        conquistas_dados = dados["conquistas"]
        if not isinstance(jogador_dados, dict) or not isinstance(
            conquistas_dados, dict
        ):
            raise ValueError("Estrutura de save inválida.")
        # Reconstruímos primeiro o jogador porque as conquistas consultam os seus totais.
        jogador = Jogador.de_dict(jogador_dados)
        conquistas = GestorConquistas.de_dict(jogador, conquistas_dados)
        return cls(jogador, gestor_save, conquistas)
