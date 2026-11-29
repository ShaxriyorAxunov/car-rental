.PHONY: install test lint run docker-build docker-run

install:
	pip install -r requirements-dev.txt

test:
	pytest -v

lint:
	flake8 app tests

run:
	python -m app.main

docker-build:
	docker build -t car-rental:local .

docker-run:
	docker compose up --build
