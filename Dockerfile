FROM python:3.11-slim

COPY --from=ghcr.io/astral-sh/uv:0.13.16 /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project

COPY README.md ./
COPY src/ src/
RUN uv sync --locked

COPY model/ model/

ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

CMD ["fastapi", "run", "src/heart_prediction/api.py"]
