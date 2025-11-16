FROM python:3.11.0

# Step 2: Set environment variables
# Prevents Python from writing pyc files to disc
ENV PYTHONDONTWRITEBYTECODE 1
# Prevents Python from buffering stdout and stderr
ENV PYTHONUNBUFFERED 1
# Poetry environment variables
ENV POETRY_VERSION 1.8.2
ENV POETRY_HOME "/opt/poetry"
ENV POETRY_VIRTUALENVS_IN_PROJECT true
ENV PATH "$POETRY_HOME/bin:$PATH"

# Step 3: Install Poetry
RUN curl -sSL https://install.python-poetry.org | python3 -

WORKDIR /app

COPY . /app

# Step 6: Install project dependencies
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi

# Step 7: Expose the port Uvicorn will listen on
EXPOSE 3000

# Step 8: Run the FastAPI application using Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "3000"]
