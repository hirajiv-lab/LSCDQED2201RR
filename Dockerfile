FROM python:3.12-slim

Install system dependencies
RUN apt-get update && apt-get install -y
gcc
g++
git
make
&& rm -rf /var/lib/apt/lists/*

Create working directory
WORKDIR /app

Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

Copy source code
COPY src/ ./src/
COPY tests/ ./tests/
COPY examples/ ./examples/

Install package in development mode
RUN pip install -e .

Create non-root user
RUN useradd -m -u 1000 quantum && chown -R quantum:quantum /app
USER quantum

Default command
CMD ["python", "-m", "dynamiqed.cli", "--help"]
