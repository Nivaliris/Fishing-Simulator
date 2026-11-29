# Fishing Simulator

Projeto de Programação Orientada a Objetos em Python, exclusivamente no terminal.
O objetivo é pescar peixes e completar minijogos cuja avaliação depende do tempo
de resposta. Nesta versão inicial, **nenhuma funcionalidade está implementada**.

## Responsabilidades

- **Parte A:** `models/` e `services/` — peixes, jogador e sistema de pesca.
- **Parte B:** `minijogos/`, `main.py` e `demo.py` — minijogos, menu e demonstração.
- **Conjunto:** infraestrutura de testes e CI. Cada elemento escreve os testes da sua parte.

## Preparar o ambiente

Python 3.10 ou superior (CI: Python 3.12). Na raiz do projeto:

```bash
python -m venv .venv
```

Ativar no Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No macOS/Linux: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements-dev.txt
```

## Validação local

```bash
python -m ruff format --check .
python -m ruff check .
python -m mypy .
python -m pytest -v --cov --cov-report=term-missing --cov-report=html
```

O relatório HTML fica em `htmlcov/index.html`. Inicialmente, os únicos testes
ativos verificam a importação dos módulos. Não representam testes funcionais.
Não existe um mínimo de cobertura nesta fase, pois ainda não há código funcional.
Adicionar os testes reais nos respetivos ficheiros durante a implementação.

## Executar o jogo (quando implementado)

```bash
python main.py
python main.py --demo
```

Atualmente estes comandos não iniciam um jogo: os ficheiros estão vazios de lógica.

## GitHub

Convenção de branches: `TRIGRAMA/fs/o-que-foi-feito`.
Exemplo: `IOF/fs/adicionar-minijogos`.

Abrir um Pull Request por tarefa para `main` e pedir revisão ao colega.
O workflow `.github/workflows/ci.yml` executa automaticamente formatação,
lint, análise de tipos, testes e cobertura nos pushes e PRs para `main`.
Para exigir que a CI passe antes do merge, configurar a proteção da branch
`main` no GitHub, se disponível no plano do repositório.
