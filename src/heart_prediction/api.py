from fastapi import FastAPI
from heart_prediction import config
from heart_prediction.logger import configure_logging
from heart_prediction.predict import load_model, predict
from heart_prediction.schemas import Patient, Prediction

configure_logging()
model = load_model()

app = FastAPI(title="Heart Disease Prediction API", version="1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict_heart_disease(patient: Patient) -> Prediction:
    probability = predict(model, patient)
    return Prediction(
        heart_disease_probability=round(probability, 4),
        heart_disease=probability >= config.THRESHOLD,
    )
