##@ Project Utilities
.PHONY: help install

help: ## Show this help message
	@awk 'BEGIN {FS = ":.*##"; printf "\nUsage:\n make \033[36m<target>\033[0m\n"} /^[a-zA-Z_-]+:.*?##/ { printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2 } /^##@/ { printf "\n\033[1m%s\033[0m\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

install: ## Install dependencies for the project
	@echo "Installing dependencies..."
	pip install -r requirements.txt

serve: ## Start the development server
	@echo "Starting server..."
	flask --app src.app:app --debug run
