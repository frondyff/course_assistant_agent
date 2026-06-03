SHELL := /bin/bash
.DEFAULT_GOAL := help

PYTHON ?= ../.venv/bin/python
QUESTION ?= I want a machine learning path next term, but I am not sure if COMP 551 is safe.
STUDENT_ID ?= s001

.PHONY: help install run live eval evidence test lint typecheck check

help:
	@echo "McGill Course Advisor Agent"
	@echo "  make install   Install dependencies into the active Python environment"
	@echo "  make run       Run one advising request"
	@echo "  make live      Run one live OpenAI Agents SDK advising request"
	@echo "  make eval      Run deterministic eval cases"
	@echo "  make evidence  Build transcripts, eval summary, and HTML evidence packet"
	@echo "  make test      Run pytest"
	@echo "  make check     Run lint, typecheck, and tests"

install:
	$(PYTHON) -m pip install -r requirements.txt

run:
	PYTHONPATH=src $(PYTHON) -m course_assistant.cli --student-id "$(STUDENT_ID)" --question "$(QUESTION)"

live:
	PYTHONPATH=src $(PYTHON) -m course_assistant.cli --live --student-id "$(STUDENT_ID)" --question "$(QUESTION)"

eval:
	PYTHONPATH=src $(PYTHON) scripts/run_eval.py

evidence:
	PYTHONPATH=src $(PYTHON) scripts/build_evidence.py

test:
	PYTHONPATH=src $(PYTHON) -m pytest -q

lint:
	PYTHONPATH=src ../.venv/bin/ruff check src tests scripts

typecheck:
	PYTHONPATH=src ../.venv/bin/mypy src tests scripts

check: lint typecheck test
