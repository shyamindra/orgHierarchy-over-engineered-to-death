.PHONY: help install test run clean docker-build docker-run populate-data

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies
	pip install -r requirements.txt

test: ## Run all tests
	pytest

test-cov: ## Run tests with coverage
	pytest --cov=app --cov-report=html --cov-report=term

test-watch: ## Run tests in watch mode
	pytest-watch

run: ## Run the application locally
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

run-prod: ## Run the application in production mode
	uvicorn app.main:app --host 0.0.0.0 --port 8000

docker-build: ## Build Docker image
	docker build -t org-hierarchy .

docker-run: ## Run with Docker Compose
	docker-compose up --build

docker-stop: ## Stop Docker containers
	docker-compose down

populate-data: ## Populate database with sample data
	python scripts/populate_sample_data.py

clean: ## Clean up generated files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf htmlcov/
	rm -rf .coverage
	rm -f org_hierarchy.db

format: ## Format code with black and isort
	black app/ tests/
	isort app/ tests/

lint: ## Run linting checks
	flake8 app/ tests/
	black --check app/ tests/
	isort --check-only app/ tests/

type-check: ## Run type checking with mypy
	mypy app/

check-all: format lint type-check test ## Run all checks (format, lint, type-check, test)

setup-dev: install populate-data ## Set up development environment 