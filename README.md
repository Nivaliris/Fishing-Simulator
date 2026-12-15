# Fishing Simulator

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Terminal-16838B)
![Tests](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)
![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?logo=githubactions&logoColor=white)

## 1. Sobre o projeto

O Fishing Simulator é um projeto académico de Programação Orientada a Objetos (POO), desenvolvido em Python e executado exclusivamente através do terminal.

O objetivo consiste em capturar diferentes espécies de peixes através da realização de minijogos, cuja classificação depende da precisão e do tempo de resposta do jogador. O jogador acumula pontos, desenvolve o inventário e desbloqueia conquistas ao longo de várias sessões.

O projeto aplica os conhecimentos adquiridos durante as aulas e explora técnicas adicionais de programação orientada a objetos, mantendo uma implementação modular, documentada e testável.

## 2. Funcionalidades

- Sistema de pesca com cinco espécies e cinco raridades.
- Minijogos de sequência, precisão e cálculo rápido.
- Avaliação do desempenho através do tempo e da correção das respostas.
- Captura garantida após um desafio bem-sucedido, com raridades influenciadas pelo desempenho.
- Pontuação, inventário, estatísticas e catálogo de peixes.
- Sistema de oito conquistas, com notificações de desbloqueio únicas.
- Menu interativo e apresentação no terminal.
- Modo de demonstração independente da implementação real e do progresso guardado.
- Criação e identificação do jogador, gravação automática e recuperação do progresso entre sessões.

## 3. Estrutura do projeto

| Diretório / Ficheiro | Responsabilidade |
|---|---|
| `models/` | Representação dos peixes, raridades e jogador. |
| `services/` | Sistema de pesca, criação de peixes e persistência JSON. |
| `minijogos/` | Classe abstrata e implementação dos três desafios. |
| `achievements/` | Conquistas, critérios de desbloqueio, histórico e observadores. |
| `utils/terminal.py` | Apresentação e leitura de dados no terminal. |
| `utils/sessao.py` | Coordenação do estado persistente do jogador e das conquistas. |
| `tests/unit/` | Testes unitários da Parte A e da Parte B. |
| `tests/integration/` | Testes dos contratos, menu, persistência e fluxo real do jogo. |
| `.github/workflows/` | Configuração da integração contínua. |
| `main.py` | Ponto de entrada e fluxo principal do jogo. |
| `demo.py` | Objetos simulados para o modo de demonstração. |
| `saves/` | Progresso local, criado automaticamente e ignorado pelo Git. |
| `Makefile` | Comandos de desenvolvimento e validação. |
| `pyproject.toml` | Configuração das ferramentas de desenvolvimento. |
| `requirements-dev.txt` | Dependências de desenvolvimento. |

## 4. Divisão de responsabilidades

### Parte A — Sistema de pesca

- Representação dos peixes e respetivas características.
- Gestão dos dados do jogador, pontos, inventário e estatísticas.
- Sorteio ponderado das espécies e catálogo de peixes.
- Factory Pattern para criação de peixes independentes e geração de pesos.
- Serialização e desserialização de peixes e jogador.
- Leitura e escrita atómica de ficheiros JSON através de `GestorSave`.

### Parte B — Interação e desafios

- Minijogos e avaliação temporal.
- Menu principal, fluxo de execução e apresentação do terminal.
- Modo de demonstração independente.
- Sistema de conquistas através de Strategy Pattern e Observer Pattern.
- Integração do progresso do jogador com o sistema de conquistas.
- Coordenação da gravação e recuperação do estado através de `Sessao`.

### Responsabilidades conjuntas

- Integração dos componentes e manutenção dos contratos.
- Documentação interna, testes automatizados e revisão de código.
- Manutenção da infraestrutura de CI.

Cada elemento é responsável pela implementação, documentação e testes das suas funcionalidades. A validação da integração é uma responsabilidade conjunta.

## 5. Programação Orientada a Objetos

| Conceito | Aplicação |
|---|---|
| Abstração | `Minijogo`, `Estrategia` e `Observador` definem comportamentos comuns. |
| Herança | Especialização de minijogos, critérios de desbloqueio e observadores. |
| Encapsulamento | Atributos internos e propriedades de leitura em `Peixe`, `Jogador` e outras classes. |
| Polimorfismo | O menu executa diferentes minijogos pelo método `jogar()`; as conquistas delegam a avaliação a diferentes estratégias. |
| Composição | `Jogador` contém objetos `Peixe`; `Conquista` contém uma estratégia; `Sessao` agrega jogador e gestor de conquistas. |
| Construtores | Inicialização e validação dos objetos antes da sua utilização. |

### Técnicas de autodescoberta

| Técnica | Finalidade | Estado |
|---|---|---|
| Factory Pattern | Centralizar o catálogo e a criação de novas capturas em `PeixeFactory`. | Implementado |
| Strategy Pattern | Reutilizar diferentes critérios de desbloqueio de conquistas. | Implementado |
| Observer Pattern | Comunicar o resultado de cada tentativa ao gestor de conquistas. | Implementado |
| Protocol | Definir contratos estruturais entre o menu, pesca e jogador. | Implementado |
| Injeção de dependências | Substituir pesca, jogador, minijogos ou gerador aleatório em testes. | Implementado |
| Enum | Representar o conjunto de raridades do jogo. | Implementado |
| Serialização | Converter objetos em dados e reconstruí-los através de `para_dict()` e `de_dict()`. | Implementado |
| Escrita atómica | Escrever o JSON temporário antes de substituir o save anterior. | Implementado |

As técnicas adicionais devem ser compreendidas, justificadas e devidamente documentadas pelos elementos responsáveis.

### Fluxo de uma tentativa

```text
FishingSimulator
  ├─ Minijogo.jogar() → score
  ├─ SistemaPesca.capturar(score) → Peixe ou None
  ├─ Classificação final → 0 se não houver captura
  ├─ Jogador.registar(score, peixe)
  ├─ PublicadorPesca.notificar(EventoPesca)
  │    └─ GestorConquistas.atualizar(evento)
  │         ├─ Progresso → consulta Jogador.pontos e Jogador.capturas
  │         └─ Conquista → Estrategia.atingiu(progresso)
  └─ Sessao.guardar() → GestorSave.guardar(dados)
```

O jogador é a fonte única dos pontos, das tentativas e do número de capturas. `Progresso` não duplica esses contadores: consulta-os através de `FonteProgresso` e mantém apenas a última classificação e a sequência de resultados BOA.

## 6. Normas de desenvolvimento e documentação

De acordo com as orientações do docente, a documentação interna constitui uma parte importante da avaliação. O código deve ser inteligível, possuir nomenclatura adequada e evidenciar a compreensão das técnicas utilizadas.

Cada classe deve possuir uma breve descrição da sua responsabilidade, propósito e relação com outras classes, quando relevante. Os métodos devem ser documentados quando o seu comportamento ou regras necessitarem de esclarecimento.

```python
class Minijogo(ABC):
    "Classe abstrata que define os desafios e a avaliação pelo tempo."
```

```python
class GestorConquistas(Observador):
    "Classe que liga os eventos de pesca às estratégias de desbloqueio."
```

Os comentários internos explicam decisões importantes, regras do jogo e comportamentos não imediatamente evidentes. Devem ser evitados comentários redundantes que apenas repetem o significado de uma instrução.

### Convenções de código

- Classes em `PascalCase`; métodos, funções, atributos e módulos em `snake_case`.
- Comentários e docstrings em português; constantes com nomes descritivos.
- Type hints nos parâmetros e nos valores de retorno.
- Separação de responsabilidades e utilização de soluções simples e compreensíveis.
- Evitar duplicação de código e de estado.
- Acompanhar novas funcionalidades com testes automatizados.
- Atualizar a documentação e os contratos quando o comportamento do código mudar.

## 7. Preparação do ambiente

### Requisitos

- Python 3.10 ou superior (a integração contínua utiliza Python 3.12).
- Git e um terminal compatível com Python.
- `make` é opcional; todos os comandos podem ser executados diretamente através do Python.

O jogo utiliza apenas a biblioteca padrão do Python. As dependências externas destinam-se exclusivamente ao desenvolvimento e aos testes.

### Ambiente virtual

Na raiz do projeto, criar o ambiente virtual:

```bash
python -m venv .venv
```

No macOS/Linux, utilizar `python3 -m venv .venv` se o comando `python` não estiver disponível.

Ativar no Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Ativar no macOS/Linux:

```bash
source .venv/bin/activate
```

Instalar as dependências de desenvolvimento:

```bash
python -m pip install -r requirements-dev.txt
```

## 8. Executar o projeto

### Modo normal

```bash
python main.py
```

Na primeira execução, o jogo pede um nome não vazio e cria o progresso. Nas execuções seguintes, recupera automaticamente o jogador, o inventário, os pontos, as tentativas e as conquistas guardadas.

### Modo de demonstração

```bash
python main.py --demo
```

Permite experimentar os minijogos, menu e conquistas com capturas simuladas. Os dados permanecem apenas em memória durante a sessão; este modo não lê nem escreve o save real, mesmo quando é fornecido o argumento `--save`.

### Menu principal

```text
--- FISHING SIMULATOR ----------------

[1] Pescar
[2] Inventário
[3] Estatísticas
[4] Catálogo
[5] Conquistas

[M] Mostrar menu
[0] Sair
```

O menu é apresentado no início do jogo e novamente apenas quando solicitado através de M. As cores ANSI podem ser desativadas através da variável de ambiente `NO_COLOR`. A opção 0 termina a sessão; EOF e Ctrl+C também são tratados.

### Minijogos e pontuação

| Minijogo | Objetivo |
|---|---|
| Sequência | Reproduzir corretamente cinco algarismos apresentados. |
| Precisão | Adivinhar um número entre 1 e 10, com até três tentativas e tempo acumulado. |
| Cálculo rápido | Resolver uma operação aritmética simples de soma ou subtração. |

Por defeito, os limites temporais são inclusivos e configuráveis individualmente para cada desafio:

| Classificação | Tempo de resposta correta | Pontos |
|---|---|---:|
| BOA! | Até 3 segundos | 100 |
| OK! | Mais de 3 e até 6 segundos | 70 |
| MEH... | Mais de 6 e até 10 segundos | 40 |
| TENTASTE! | Resposta errada ou mais de 10 segundos | 0 |

Uma tentativa concluída conta para as estatísticas, mesmo quando falha. Uma classificação BOA, OK ou MEH garante uma captura e atribui os pontos correspondentes. Uma resposta errada ou fora do tempo resulta em TENTASTE, sem captura nem pontos. O jogador recebe a classificação final e rejeita combinações contraditórias de pontos e captura.

### Sistema de pesca e raridades

O resultado do minijogo determina o sucesso da captura. Quando o score é positivo, o sistema usa `random.choices` para selecionar uma espécie com pesos calculados por `(chance / 100) ** (100 / score)`. As espécies comuns são mais frequentes; um melhor resultado aumenta a probabilidade relativa de espécies raras. Não existe um segundo sorteio que possa anular uma resposta correta.

O atributo `chance` mantém o nome e os valores do formato original do save, mas representa agora um índice base de frequência entre 0 e 100, não uma probabilidade individual em percentagem. A raridade é derivada desse índice e permanece igual independentemente do score. A Factory cria um novo objeto com peso variável após cada seleção.

| Espécie | Índice base | Raridade | Peso possível (kg) |
|---|---:|---|---:|
| Sardinha | 85 | Comum | 0,1–0,4 |
| Carapau | 65 | Incomum | 0,2–1,0 |
| Robalo | 40 | Raro | 0,5–5,0 |
| Atum | 15 | Lendário | 5–30 |
| Espadarte | 5 | Mítico | 20–100 |

Os intervalos do índice de raridade são: Comum (80–100), Incomum (50–<80), Raro (30–<50), Lendário (10–<30) e Mítico (0–<10).

Probabilidades teóricas de cada espécie, após uma captura garantida (valores arredondados):

| Espécie | BOA (100) | OK (70) | MEH (40) |
|---|---:|---:|---:|
| Sardinha | 40,48% | 47,09% | 59,62% |
| Carapau | 30,95% | 32,10% | 30,49% |
| Robalo | 19,05% | 16,04% | 9,06% |
| Atum | 7,14% | 3,95% | 0,78% |
| Espadarte | 2,38% | 0,82% | 0,05% |

O gerador aleatório é injetável no sistema de pesca para permitir testes determinísticos, mas no jogo normal é inicializado sem uma seed fixa.

### Conquistas

| Conquista | Requisito |
|---|---|
| First Catch | Capturar 1 peixe. |
| Experienced Fisher | Capturar 10 peixes. |
| Master Fisher | Capturar 25 peixes. |
| Perfect Catch | Obter 100 pontos numa tentativa. |
| Rising Star | Acumular 500 pontos. |
| Fishing Champion | Acumular 1000 pontos. |
| On Fire | Obter 3 classificações BOA consecutivas. |
| Unstoppable | Obter 5 classificações BOA consecutivas. |

A sequência é interrompida por qualquer resultado inferior a BOA. Uma conquista desbloqueada não volta a ficar bloqueada e não é notificada novamente ao carregar o progresso.

### Gravação e carregamento

Por defeito, o modo normal guarda o progresso em `saves/progresso.json`, relativamente ao diretório de execução. A pasta é criada automaticamente e está excluída do Git.

O jogo grava o estado inicial e, depois, o estado completo após cada tentativa concluída, incluindo as conquistas recém-desbloqueadas. Uma interrupção antes de concluir um desafio não regista uma tentativa. O save anterior é substituído apenas depois de escrever o novo JSON temporário.

Para utilizar outro ficheiro de progresso:

```bash
python main.py --save saves/outro_jogador.json
```

O formato do ficheiro tem uma versão explícita. Exemplo após a primeira captura com 100 pontos:

```json
{
    "versao": 1,
    "jogador": {
        "nome": "Íris",
        "pontos": 100,
        "tentativas": 1,
        "inventario": [
            {"nome": "Sardinha", "chance": 85.0, "peso": 0.3}
        ]
    },
    "conquistas": {
        "ultimo_score": 100,
        "sequencia": 1,
        "desbloqueadas": ["First Catch", "Perfect Catch"]
    }
}
```

A raridade e o número de capturas são recalculados, evitando informação redundante. O formato de save mantém-se na versão 1; os totais históricos de saves anteriores são preservados. Os totais são consultados diretamente no jogador e não são guardados novamente no histórico das conquistas.

Caso o ficheiro esteja inválido, incompatível ou inacessível, o jogo apresenta uma mensagem e termina sem o substituir. Não é iniciado automaticamente um novo jogo sobre um save inválido. Para começar de novo, mover o ficheiro anterior para outro local ou indicar um novo caminho com `--save`. Em caso de falha de escrita, a última tentativa pode não ter sido guardada; o jogo termina com código de erro em vez de anunciar uma gravação bem-sucedida. Não utilizar simultaneamente duas instâncias do jogo com o mesmo ficheiro de progresso.

## 9. Contratos de integração

| Componente | Interface utilizada |
|---|---|
| `SistemaPesca` | `capturar(score: int) -> Peixe \| None`; `catalogo() -> str`. |
| `Jogador` | `registar(score, peixe)` (classificação final: zero sem captura, positiva com captura), `inventario()`, `estatisticas()`; propriedades `nome`, `pontos`, `tentativas` e `capturas`. |
| `Jogador` / `Peixe` | `para_dict()` e `de_dict(dados)` para converter e reconstruir objetos. |
| `GestorConquistas` | `atualizar(evento)`, `mostrar()`, `para_dict()` e `de_dict(fonte, dados)`. |
| `GestorSave` | `carregar() -> dict`, `guardar(dados) -> None` e propriedade `caminho`. |
| `Sessao` | `carregar(gestor_save)`, `guardar()`, propriedades `jogador` e `conquistas`. |

`main.py` usa os módulos reais `models.jogador` e `services.pesca` no modo normal. O nome é fornecido ao construtor `Jogador(nome)` na criação de um perfil. O construtor da Parte A continua a aceitar a inicialização sem argumentos por compatibilidade, mas o modo normal pede explicitamente o nome.

`FishingSimulator` utiliza os Protocols `Pesca` e `Jogador`; `FonteProgresso` estabelece o contrato de leitura dos pontos, tentativas e capturas para o sistema de conquistas. A atualização dos totais ocorre antes da notificação dos observadores, seguida da gravação do estado completo.

## 10. Testes e qualidade de código

| Ferramenta | Finalidade |
|---|---|
| Ruff Format | Verificação da formatação. |
| Ruff Check | Análise da qualidade do código e organização dos imports. |
| Mypy | Análise estática de tipos. |
| Pytest | Execução dos testes automatizados. |
| Coverage.py | Análise da cobertura de linhas e ramificações. |
| GitHub Actions | Integração contínua num ambiente Linux com Python 3.12. |

### Execução local

```bash
make format
python -m ruff check --fix .
make ci
```

A formatação e a correção automática dos imports são operações de desenvolvimento. A CI verifica o código sem o modificar. Para executar as verificações sem `make`:

```bash
python -m ruff format --check .
python -m ruff check .
python -m mypy .
python -m pytest -v --cov --cov-report=term-missing --cov-report=html
```

### Âmbito dos testes

- Parte A: validação de atributos, fronteiras de raridade, pesos, registo de tentativas, inventários independentes, Factory, captura garantida, distribuição ponderada determinística, round-trip de serialização e preservação do save em caso de falha.
- Parte B: classes abstratas, limites temporais, respostas corretas/incorretas, pistas, sequências, critérios de conquistas, múltiplos observadores, desbloqueio único, menu e apresentação do terminal.
- Integração: objetos reais das duas partes, fluxo do minijogo até ao JSON, recuperação de conquistas e sequências, nome do jogador, ficheiros inválidos, falhas de escrita, interrupções, isolamento da demonstração e execução do ponto de entrada num processo independente.

Os testes usam diretórios temporários, relógio e aleatoriedade controlados sempre que necessário. Não modificam o progresso real do jogador.

O relatório visual é gerado em `htmlcov/index.html`. Não existe uma percentagem mínima de cobertura obrigatória; a cobertura ajuda a identificar cenários não testados, mas não garante por si só a ausência de erros. Os artefactos gerados pelas ferramentas não devem ser incluídos no repositório.

## 11. GitHub e fluxo de desenvolvimento

### Convenção de branches

```text
TRIGRAMA/fs/descricao-da-tarefa
```

Exemplos: `IOF/fs/implement-minigames`, `IOF/fs/implement-achievements`, `IOF/fs/integrate-game-and-persistence`.

### Convenção de commits

Mensagens curtas e descritivas, preferencialmente em inglês:

```text
feat: integrate game and persistent achievements
fix: correct fishing score calculation
test: add integration tests
docs: update project documentation
chore: configure CI pipeline
```

Cada Pull Request deve possuir um objetivo específico, conter alterações relacionadas com esse objetivo, descrever as funcionalidades e respetivos testes, respeitar as responsabilidades de cada elemento e ser revisto antes do merge.

O workflow `.github/workflows/ci.yml` executa automaticamente as verificações de formatação, lint, análise estática, testes e cobertura. A branch `main` deve permanecer funcional e estável; sempre que disponível, devem ser configuradas regras de proteção para impedir a integração de código com verificações falhadas.

## 12. Contexto académico

Projeto desenvolvido no âmbito da unidade curricular de Programação Orientada a Objetos. O desenvolvimento privilegia a compreensão dos conceitos lecionados, a aplicação fundamentada de técnicas de autodescoberta e a documentação inteligível do código.

O objetivo não consiste apenas em produzir uma aplicação funcional, mas também em demonstrar a capacidade dos autores de compreender, implementar, testar e explicar soluções orientadas a objetos.
