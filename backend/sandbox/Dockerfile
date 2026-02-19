# Sandbox Environment
FROM python:3.10-slim

WORKDIR /app

# Install git and basic tools
RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

# Install common testing tools
RUN pip install pytest flake8 mypy

# Default command (overridden by executor)
CMD ["python", "--version"]
