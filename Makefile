# FilePilot Makefile
# Simple build automation for FilePilot

.PHONY: help install uninstall test clean build lint format

PYTHON := python3
PIP := pip3

help:
	@echo "FilePilot - Available targets:"
	@echo "  install     Install FilePilot locally"
	@echo "  uninstall   Uninstall FilePilot"
	@echo "  test        Run basic tests"
	@echo "  build       Build distribution packages"
	@echo "  clean       Clean build artifacts"
	@echo "  lint        Run linting checks"
	@echo "  format      Format code with black"
	@echo "  run         Run FilePilot in current directory"

install:
	$(PIP) install --break-system-packages -e .

uninstall:
	$(PIP) uninstall -y filepilot

test:
	$(PYTHON) -c "import filepilot; print('Import successful')"
	$(PYTHON) filepilot.py --version

build: clean
	$(PYTHON) -m build

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

lint:
	$(PYTHON) -m py_compile filepilot.py
	@echo "Syntax check passed"

format:
	@echo "No formatting tool configured (zero dependencies policy)"

run:
	$(PYTHON) filepilot.py

dev:
	$(PYTHON) filepilot.py .
