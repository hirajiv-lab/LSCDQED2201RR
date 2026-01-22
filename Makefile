.PHONY: install test format lint docs clean benchmark docker

install:
pip install -r requirements.txt
pip install -e .

test:
pytest tests/ --cov=dynamiqed --cov-report=html

format:
black src/dynamiqed/ tests/
isort src/dynamiqed/ tests/

lint:
mypy src/dynamiqed/
pylint src/dynamiqed/
flake8 src/dynamiqed/

docs:
cd docs && make html

clean:
rm -rf build/ dist/ *.egg-info .pytest_cache .coverage htmlcov pycache

benchmark:
python src/dynamiqed/benchmark.py
python src/dynamiqed/surface_code_real.py

docker:
docker build -t dynamiqed:latest .

run-examples:
python src/dynamiqed/dynamiqed_poc.py
python src/dynamiqed/dynamiqed_stim.py
python src/dynamiqed/comparison.py

research:
@echo "Research Paper Components:"
@echo "1. Algorithm: Dynamic scheduling with adaptive threshold"
@echo "2. Math: Graph theory + combinatorial optimization"
@echo "3. Physics: Surface code + lattice surgery"
@echo "4. Results: 28.6% spacetime overhead reduction"

ci: format lint test benchmark
