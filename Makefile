run:
	python -m simulation.cli

test:
	pytest

lint:
	flake8 src/