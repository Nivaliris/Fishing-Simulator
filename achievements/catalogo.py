"Parte B — conquistas disponíveis numa nova sessão."

from achievements.conquista import Conquista
from achievements.strategies.capturas import EstrategiaCapturas
from achievements.strategies.pontuacao import EstrategiaPontuacao
from achievements.strategies.sequencia import EstrategiaSequencia


def criar_conquistas() -> list[Conquista]:
    # Reutilizamos três estratégias com objetivos diferentes nas oito conquistas.
    # Cada sessão cria objetos novos para não partilhar conquistas desbloqueadas.
    return [
        Conquista("First Catch", "Capturar 1 peixe.", EstrategiaCapturas(1)),
        Conquista("Experienced Fisher", "Capturar 10 peixes.", EstrategiaCapturas(10)),
        Conquista("Master Fisher", "Capturar 25 peixes.", EstrategiaCapturas(25)),
        Conquista(
            "Perfect Catch", "Obter 100 pontos.", EstrategiaPontuacao(100, False)
        ),
        Conquista("Rising Star", "Acumular 500 pontos.", EstrategiaPontuacao(500)),
        Conquista(
            "Fishing Champion", "Acumular 1000 pontos.", EstrategiaPontuacao(1000)
        ),
        Conquista("On Fire", "Obter 3 BOA seguidos.", EstrategiaSequencia(3)),
        Conquista("Unstoppable", "Obter 5 BOA seguidos.", EstrategiaSequencia(5)),
    ]
