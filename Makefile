SHELL         := /bin/bash
.SHELLFLAGS   := -euo pipefail -c
.DEFAULT_GOAL := help

help: ## Lists the commands
	@awk -F ':.*## ' '/^[a-z]+:.*## /{printf "  make %-7s %s\n", $$1, $$2}' Makefile

run: ## Starts the provider at http://127.0.0.1:3310
	@uv run run.py

check: ## Tries every plugin on its site; one plugin: make check p=RareFilmm
	@uv run validate.py $(p)

test: ## Runs the API tests
	@uv run -m unittest discover -s tests

build: ## Builds the Docker image
	@docker compose build

up: ## Starts the provider in Docker
	@docker compose up -d --build

stop: ## Stops the provider in Docker
	@docker compose down

logs: ## Follows the Docker log
	@docker compose logs -f

clean: ## Deletes the Python cache
	@find . -name .venv -prune -o -name __pycache__ -prune -exec rm -rf {} +

.ONESHELL:
.PHONY: help run check test build up stop logs clean
