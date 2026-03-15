install:
	python -m pip install --upgrade pip
	python -m pip install -e ".[dev]"

run:
	uvicorn app.main:app --reload

test:
	pytest

lint:
	ruff check .

format:
	black .
