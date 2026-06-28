.PHONY: help
help: ## Show this help
	@echo "Available targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

test: ## Run tests
	pytest tests/ -v --tb=short

test-fast: ## Run tests without coverage
	pytest tests/ -q --tb=short

test-cov: ## Run tests with coverage report
	pytest tests/ --cov=app --cov-report=html

lint: ## Run code linting
	flake8 app/ tests/
	black --check app/ tests/
	isort --check-only app/ tests/

format: ## Format code
	black app/ tests/
	isort app/ tests/

db-init: ## Initialize database
	docker compose -f docker-compose.test.yml up -d
	sleep 5
	python scripts/init_db.py

db-migrate: ## Create database migration
	alembic revision --autogenerate -m "$(msg)"

db-upgrade: ## Upgrade database
	alembic upgrade head

db-downgrade: ## Downgrade database
	alembic downgrade -1

import-data: ## Import sample data
	python scripts/import_data.py students data/sample_students.csv
	python scripts/import_data.py books data/sample_books.csv
	python scripts/import_data.py records data/sample_records.csv

docker-up: ## Start development environment
	docker compose up --build

docker-down: ## Stop development environment
	docker compose down

clean: ## Clean temporary files
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name ".coverage" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type d -name "logs" -exec rm -rf {} +

.DEFAULT_GOAL := help
