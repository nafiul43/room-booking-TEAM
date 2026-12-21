PYTHON := $(shell command -v python3.12 >/dev/null 2>&1 && echo python3.12 || echo python3)
VENV := backend/.venv
BIN := $(VENV)/bin

.PHONY: setup backend frontend test verify

setup:
	$(PYTHON) -m venv $(VENV)
	$(BIN)/python -m pip install --quiet --upgrade pip
	$(BIN)/python -m pip install --quiet -e "backend[dev]"
	npm --prefix frontend install

backend:
	cd backend && .venv/bin/python -m uvicorn roombooker.api:app --reload --port 8000

frontend:
	npm --prefix frontend run dev

test:
	$(BIN)/python -m pytest backend/tests

verify:
	$(BIN)/ruff check backend
	$(BIN)/python -m pytest backend/tests
	npm --prefix frontend run test -- --run
	npm --prefix frontend run build
