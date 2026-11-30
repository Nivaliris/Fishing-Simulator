# Fishing Simulator

Projeto de Programação Orientada a Objetos em Python, exclusivamente no terminal.
O objetivo é pescar peixes e completar minijogos cuja avaliação depende do tempo
de resposta. A parte B inclui os minijogos, avaliação temporal, menu e modo de demonstração.

## Responsabilidades

- **Parte A:** `models/` e `services/` — peixes, jogador e sistema de pesca.
- **Parte B:** `minijogos/`, `utils/`, `main.py` e `demo.py` — minijogos, menu e demonstração.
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

O relatório HTML fica em `htmlcov/index.html`. Os testes incluem importação, minijogos e integração do menu com objetos simulados.
Não existe um mínimo de cobertura obrigatório nesta fase.

## Executar o jogo

```bash
python main.py
python main.py --demo
```

O menu é mostrado no início. Usa `M` para voltar a consultá-lo e `0` para sair.
As cores ANSI são opcionais (define `NO_COLOR` para as desativar).

O modo `--demo` funciona sem a parte A e utiliza capturas simuladas.
Sem essa opção, o programa utiliza `SistemaPesca` e `Jogador` quando disponíveis.
O contrato exige construtores sem argumentos, `capturar(score)`,
`registar(score, peixe)`, `inventario()`, `estatisticas()` e `catalogo()`.

## GitHub

Convenção de branches: `TRIGRAMA/fs/o-que-foi-feito`.
Exemplo: `IOF/fs/adicionar-minijogos`.

Abrir um Pull Request por tarefa para `main` e pedir revisão ao colega.
O workflow `.github/workflows/ci.yml` executa automaticamente formatação,
lint, análise de tipos, testes e cobertura nos pushes e PRs para `main`.
Para exigir que a CI passe antes do merge, configurar a proteção da branch
`main` no GitHub, se disponível no plano do repositório.
