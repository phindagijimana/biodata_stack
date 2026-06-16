.PHONY: help install serve build strict test lint clean

help:
	@echo "BioDataStack — common tasks"
	@echo ""
	@echo "  make install   pip install -e '.[docs,dev]'"
	@echo "  make serve     mkdocs serve (http://127.0.0.1:8000)"
	@echo "  make build     mkdocs build"
	@echo "  make strict    mkdocs build --strict (matches CI)"
	@echo "  make test      pytest"
	@echo "  make lint      ruff check src tests"
	@echo "  make clean     remove build artifacts"

install:
	pip install -e ".[docs,dev]"

serve:
	mkdocs serve

build:
	mkdocs build

strict:
	mkdocs build --strict

test:
	pytest

lint:
	ruff check src tests

clean:
	rm -rf site build dist *.egg-info .pytest_cache .ruff_cache .mypy_cache htmlcov
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
