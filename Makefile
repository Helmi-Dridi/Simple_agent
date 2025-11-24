.PHONY: help build build-nocache up down restart logs clean

help:
	@echo Available commands:
	@echo   make build         - Build Docker images
	@echo   make build-nocache - Build Docker images without cache
	@echo   make up            - Start containers
	@echo   make down          - Stop containers
	@echo   make restart       - Restart containers
	@echo   make logs          - View container logs
	@echo   make clean         - Stop containers and remove volumes

build:
	docker-compose build

build-nocache:
	docker-compose build --no-cache

up:
	docker-compose up -d
	@echo Agent is running at http://localhost:8501

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

clean:
	docker-compose down -v
