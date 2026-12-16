# Heart Disease Prediction (End-to-End MLOps Pipeline)

End-to-end Machine Learning classification project using Kaggle Heart Failure Prediction dataset (918 records, 11 features), MLflow experiment tracking & model registry, FastAPI with Pydantic validation, and Docker.

## Quickstart
1. uv sync
2. uv run train
3. uv run register
4. uv run export
5. uv run predict
6. uv run fastapi dev src/heart_prediction/api.py

## Docker
1. docker build -t heart-api .
2. docker run -d --rm --name heart -p 8000:8000 heart-api
