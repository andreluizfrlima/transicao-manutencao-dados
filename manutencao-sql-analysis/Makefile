.PHONY: sanitizar carga teste tudo

PYTHON := $(shell if [ -f .venv/bin/python ]; then echo .venv/bin/python; else echo python3; fi)
PYTEST := $(shell if [ -f .venv/bin/pytest ]; then echo .venv/bin/pytest; else echo pytest; fi)

sanitizar:
	$(PYTHON) scripts/sanitizar_cmms.py

carga:
	$(PYTHON) scripts/carregar.py

teste:
	$(PYTEST) -q

tudo: sanitizar carga teste
