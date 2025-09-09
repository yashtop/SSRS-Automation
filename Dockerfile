# 1. Use an official Python runtime as a parent image
FROM python:3.10-slim

# 2. Set environment variables to improve container build and run behavior
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
ENV POETRY_VERSION=1.7.1
ENV POETRY_HOME=/opt/poetry
ENV POETRY_VENV=/opt/poetry/venv
ENV PATH="$POETRY_HOME/bin:$POETRY_VENV/bin:$PATH"

# 3. Install system dependencies required for Poetry and some Python packages
RUN apt-get update && apt-get install -y curl gcc

# 4. Install Poetry
RUN curl -sSL https://install.python-poetry.org | python3 -

# 5. Set working directory
WORKDIR /app

# 6. Copy dependency definition files
COPY pyproject.toml poetry.lock* ./

# 7. Install project dependencies
#    --no-root: Don't install the project itself, only its dependencies.
#    --only main: Only install production dependencies, skip dev group.
RUN poetry install --no-interaction --no-ansi --no-root --only main

# 8. Copy the application source code into the container
COPY src/ ./src/
COPY config/ ./config/

# 9. Expose the port for the Flower monitoring UI
EXPOSE 5555

# 10. The default command to run when the container starts
CMD ["celery", "-A", "src.orchestration.celery_app.app", "worker", "--loglevel=info"]
