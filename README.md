# Fishing Simulator

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Terminal-16838B)
![Tests](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)
![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?logo=githubactions&logoColor=white)

## 1. Sobre o projeto

O Fishing Simulator é um projeto académico de Programação Orientada a Objetos (POO), desenvolvido em Python e executado exclusivamente através do terminal.

O objetivo consiste em capturar diferentes espécies de peixes através da realização de minijogos, cuja classificação depende da precisão e do tempo de resposta do jogador.

O projeto procura aplicar os conhecimentos adquiridos durante as aulas e explorar técnicas adicionais de programação orientada a objetos, mantendo uma implementação simples, modular, documentada e testável.

## 2. Funcionalidades

- Sistema de pesca com diferentes espécies e raridades.
- Minijogos de sequência, precisão e cálculo rápido.
- Avaliação do desempenho através do tempo de resposta.
- Sistema de pontuação.
- Inventário e estatísticas do jogador.
- Catálogo de peixes.
- Sistema de oito conquistas.
- Menu interativo no terminal.
- Modo de demonstração independente.
- Sistema de gravação e carregamento do progresso (planeado).

## 3. Estrutura do projeto

| Diretório / Ficheiro | Responsabilidade |
|---|---|
| `models/` | Representação dos peixes e do jogador. |
| `services/` | Lógica do sistema de pesca. |
| `minijogos/` | Classe abstrata e implementação dos minijogos. |
| `achievements/` | Sistema de conquistas e estratégias de desbloqueio. |
| `utils/` | Funcionalidades auxiliares e apresentação do terminal. |
| `tests/unit/` | Testes unitários. |
| `tests/integration/` | Testes de integração. |
| `.github/workflows/` | Configuração da integração contínua. |
| `main.py` | Ponto de entrada e fluxo principal do jogo. |
| `demo.py` | Implementação simulada para desenvolvimento independente. |
| `pyproject.toml` | Configuração das ferramentas de desenvolvimento. |
| `requirements-dev.txt` | Dependências de desenvolvimento. |

## 4. Divisão de responsabilidades

### Parte A — Sistema de pesca

- Representação dos peixes e respetivas características.
- Gestão dos dados do jogador.
- Probabilidades de captura.
- Inventário, estatísticas e catálogo.
- Factory Pattern para criação de peixes (planeado).
- Gravação e carregamento do progresso (planeado).

### Parte B — Interação e desafios

- Minijogos e avaliação temporal.
- Menu principal e fluxo de execução.
- Apresentação do terminal.
- Modo de demonstração.
- Sistema de conquistas.
- Strategy Pattern e Observer Pattern.

### Responsabilidades conjuntas

- Integração dos componentes.
- Documentação interna.
- Testes automatizados.
- Revisão de código.
- Manutenção da infraestrutura de CI.

Cada elemento é responsável pela implementação, documentação e testes das suas funcionalidades.

## 5. Programação Orientada a Objetos

O projeto aplica os seguintes conceitos:

| Conceito | Aplicação |
|---|---|
| Abstração | Definição de comportamentos comuns através de classes abstratas. |
| Herança | Especialização dos minijogos e estratégias de desbloqueio. |
| Encapsulamento | Gestão dos atributos e do estado interno dos objetos. |
| Polimorfismo | Execução de diferentes comportamentos através de métodos comuns. |
| Composição | Associação de objetos com responsabilidades complementares. |
| Construtores | Inicialização e configuração dos objetos. |

### Autodescoberta

Para complementar os conhecimentos adquiridos nas aulas, o projeto explora técnicas adicionais:

| Técnica | Finalidade | Estado |
|---|---|---|
| Strategy Pattern | Reutilizar diferentes critérios de desbloqueio de conquistas. | Implementado |
| Observer Pattern | Notificar o sistema de conquistas após cada tentativa de pesca. | Implementado |
| Protocol | Definir contratos de comunicação entre componentes. | Implementado |
| Injeção de dependências | Permitir desenvolvimento e testes independentes. | Implementado |
| Factory Pattern | Centralizar a criação dos objetos Peixe. | Planeado |
| Serialização | Guardar e reconstruir o estado dos objetos. | Planeado |

As técnicas adicionais devem ser compreendidas, justificadas e devidamente documentadas pelos elementos responsáveis.

## 6. Normas de desenvolvimento e documentação

De acordo com as orientações do docente, a documentação interna constitui uma parte importante da avaliação do projeto.

O código deve ser inteligível, possuir nomenclatura adequada e evidenciar a compreensão das técnicas utilizadas.

### Documentação de classes

Cada classe deve possuir uma breve descrição que explique:

- A sua responsabilidade.
- O seu propósito no projeto.
- A relação com outras classes, quando relevante.
- A utilização de técnicas de POO, quando aplicável.

Exemplo de documentação de uma classe abstrata:

```python
class Minijogo(ABC):
    """Classe abstrata que define os desafios e a avaliação pelo tempo."""
```

Exemplo de documentação de uma classe que relaciona diferentes objetos:

```python
class GestorConquistas(Observador):
    """Classe que liga os eventos de pesca às estratégias de desbloqueio."""
```

### Documentação de métodos

Os métodos devem ser documentados quando o seu comportamento, finalidade ou regras necessitarem de esclarecimento.

```python
def verificar(self, progresso: Progresso) -> bool:
    """Verifica se os requisitos da conquista foram atingidos."""
```

### Comentários internos

Os comentários devem explicar decisões importantes, regras do jogo e comportamentos que não sejam imediatamente evidentes.

```python
# Uma classificação inferior a BOA interrompe a sequência.
if score == 100:
    self.sequencia += 1
else:
    self.sequencia = 0
```

Devem ser evitados comentários redundantes que apenas repetem o significado de uma instrução.

### Convenções de código

- Utilizar nomenclatura clara e descritiva.
- Manter os comentários e docstrings em português.
- Utilizar PascalCase nos nomes das classes.
- Utilizar snake_case nos nomes dos métodos, funções e atributos.
- Utilizar type hints nos parâmetros e valores de retorno.
- Separar as classes de acordo com as suas responsabilidades.
- Evitar duplicação de código e de estado.
- Privilegiar soluções simples e compreensíveis.
- Documentar as técnicas adicionais de autodescoberta.
- Acompanhar novas funcionalidades com testes automatizados.

A documentação deve ser atualizada sempre que o comportamento do código seja alterado.

## 7. Preparação do ambiente

### Requisitos

- Python 3.10 ou superior.
- Git.
- Terminal compatível com Python.

A integração contínua utiliza Python 3.12.

### Ambiente virtual

Na raiz do projeto, executar:

```bash
python -m venv .venv
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### Dependências de desenvolvimento

```bash
python -m pip install -r requirements-dev.txt
```

O jogo utiliza a biblioteca padrão do Python, não necessitando de dependências externas para a sua execução.

## 8. Executar o projeto

### Modo normal

```bash
python main.py
```

Utiliza as implementações reais de `SistemaPesca` e `Jogador`, quando disponíveis.

### Modo de demonstração

```bash
python main.py --demo
```

Permite experimentar os minijogos, o menu e as conquistas sem depender da implementação da parte A.

As capturas realizadas neste modo são simuladas.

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

O menu é apresentado no início do jogo e pode ser novamente consultado através da opção M.

As cores ANSI podem ser desativadas através da variável de ambiente `NO_COLOR`.

### Sistema de pontuação

| Classificação | Pontos |
|---|---:|
| BOA! | 100 |
| OK! | 70 |
| MEH... | 40 |
| TENTASTE! | 0 |

Os limites de tempo são configuráveis individualmente para cada minijogo.

### Sistema de conquistas

O sistema utiliza Strategy Pattern para avaliar os requisitos de desbloqueio e Observer Pattern para receber os resultados das tentativas de pesca.

Atualmente, as conquistas são mantidas em memória durante a sessão do jogo.

A integração definitiva com a pontuação total e o número de capturas do objeto Jogador será realizada em conjunto com a parte A, evitando a duplicação de estado.

## 9. Contratos de integração

Os componentes devem respeitar as interfaces de comunicação acordadas entre os elementos.

### SistemaPesca

- `capturar(score)`
- `catalogo()`

### Jogador

- `registar(score, peixe)`
- `inventario()`
- `estatisticas()`

A implementação atual do modo normal pressupõe construtores sem argumentos.

Para a integração definitiva das conquistas, o objeto Jogador deverá disponibilizar também as propriedades `pontos` e `capturas`.

A persistência do jogador e das conquistas será definida durante a implementação do sistema de save.

## 10. Testes e qualidade de código

O projeto utiliza ferramentas de desenvolvimento para garantir a qualidade, consistência e funcionamento do código.

| Ferramenta | Finalidade |
|---|---|
| Ruff Format | Verificação da formatação. |
| Ruff Check | Análise da qualidade do código. |
| Mypy | Análise estática de tipos. |
| Pytest | Execução dos testes automatizados. |
| Coverage.py | Análise da cobertura dos testes. |
| GitHub Actions | Integração contínua. |

### Formatação

```bash
python -m ruff format --check .
```

Para aplicar a formatação automaticamente:

```bash
python -m ruff format .
```

### Lint

```bash
python -m ruff check .
```

### Análise estática

```bash
python -m mypy .
```

### Testes automatizados

```bash
python -m pytest -v
```

### Cobertura de código

```bash
python -m pytest -v --cov --cov-report=term-missing --cov-report=html
```

O relatório visual é gerado em `htmlcov/index.html`.

Não existe uma percentagem mínima de cobertura obrigatória nesta fase. Os testes devem privilegiar a validação de comportamentos relevantes em vez do simples aumento da cobertura.

Os ficheiros gerados pelas ferramentas de desenvolvimento não devem ser incluídos no repositório.

## 11. GitHub e fluxo de desenvolvimento

### Convenção de branches

Todas as branches de desenvolvimento devem seguir a nomenclatura:

```text
TRIGRAMA/fs/descricao-da-tarefa
```

Exemplos:

```text
IOF/fs/implement-minigames
IOF/fs/implement-achievements
IOF/fs/improve-code-documentation
```

### Convenção de commits

Utilizar mensagens curtas e descritivas, preferencialmente em inglês.

```text
feat: implement achievement system
fix: correct fishing score calculation
test: add minigame unit tests
docs: improve class documentation
chore: configure CI pipeline
```

### Pull Requests

Cada Pull Request deve:

- Possuir um objetivo específico.
- Conter apenas alterações relacionadas com esse objetivo.
- Descrever as funcionalidades implementadas.
- Incluir os respetivos testes.
- Respeitar as responsabilidades de cada elemento.
- Ser revisto pelo outro elemento antes do merge.

### Integração contínua

O workflow `.github/workflows/ci.yml` executa automaticamente as verificações de formatação, lint, análise estática, testes e cobertura.

A branch `main` deve permanecer funcional e estável.

Sempre que disponível, devem ser configuradas regras de proteção da branch principal para impedir a integração de código com verificações falhadas.

## 12. Contexto académico

Projeto desenvolvido no âmbito da unidade curricular de Programação Orientada a Objetos.

O desenvolvimento privilegia a compreensão dos conceitos lecionados, a aplicação fundamentada de técnicas de autodescoberta e a documentação inteligível do código.

O objetivo não consiste apenas em produzir uma aplicação funcional, mas também em demonstrar a capacidade dos autores de compreender, implementar, testar e explicar soluções orientadas a objetos.