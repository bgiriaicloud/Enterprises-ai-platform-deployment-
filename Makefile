# ==============================================================================
# Enterprise Agentic AI Platform Automation Makefile
# ==============================================================================

.PHONY: install up down restart test lint format shell build clean help

# Default shell
SHELL := /bin/bash

# Default target
help:
	@echo "Available commands:"
	@echo "  install      Setup local virtual environment and install dependencies"
	@echo "  up           Start all core infrastructure containers (Postgres, Redis, ChromaDB)"
	@echo "  down         Stop all infrastructure containers"
	@echo "  restart      Restart all containers"
	@echo "  build        Rebuild Docker containers"
	@echo "  test         Run unit, integration, and workflow tests using pytest"
	@echo "  lint         Run ruff checks to validate code format and structure"
	@echo "  format       Auto-format codebase using black and ruff"
	@echo "  clean        Remove cache and compiled Python files"

install:
	python3 -m venv .venv
	source .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

build:
	docker-compose build --no-cache

test:
	pytest tests/

lint:
	ruff check .

format:
	ruff format .

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.py[co]" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
