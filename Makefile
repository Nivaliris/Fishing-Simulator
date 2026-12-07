    .DEFAULT_GOAL := help
PYTHON ?= python

.PHONY: help install run demo format format-check lint types test coverage ci clean

help:
	@echo Fishing Simulator - Development commands
	@echo make install       Install development dependencies
	@echo make run           Run the game
	@echo make demo          Run the demonstration mode
	@echo make format        Format Python code
	@echo make format-check  Check code formatting
	@echo make lint          Run Ruff lint checks
	@echo make types         Run Mypy type checks
	@echo make test          Run automated tests
	@echo make coverage      Run tests and generate coverage reports
	@echo make ci            Run all quality checks
	@echo make clean         Remove generated caches and reports

install:
	$(PYTHON) -m pip install -r requirements-dev.txt

run:
	$(PYTHON) main.py

demo:
	$(PYTHON) main.py --demo

format:
	$(PYTHON) -m ruff format .

format-check:
	$(PYTHON) -m ruff format --check .

lint:
	$(PYTHON) -m ruff check .

types:
	$(PYTHON) -m mypy .

test:
	$(PYTHON) -m pytest -v

coverage:
	$(PYTHON) -m pytest -v --cov --cov-report=term-missing --cov-report=html

# Run checks sequentially, stopping at the first failure.
ci:
	$(MAKE) format-check
	$(MAKE) lint
	$(MAKE) types
	$(MAKE) coverage

# Use Python for cleanup so the command also works on Windows.
clean:
	$(PYTHON) -c "from pathlib import Path; import shutil; root = Path('.'); paths = list(root.rglob('__pycache__')); [shutil.rmtree(p) for p in paths if p.is_dir() and '.venv' not in p.parts and '.git' not in p.parts]; [shutil.rmtree(root / n) for n in ('htmlcov', '.pytest_cache', '.mypy_cache', '.ruff_cache') if (root / n).is_dir()]; (root / '.coverage').unlink(missing_ok=True)"
