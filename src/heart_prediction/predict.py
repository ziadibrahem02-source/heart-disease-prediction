import mlflow
import structlog
from heart_prediction import config
from heart_prediction.logger import configure_logging
from heart_prediction.schemas import Patient

log = structlog.get_logger()

def load_model(path=config.MODEL_DIR):
    if not path.exists():
        raise FileNotFoundError(
            f"Model not found at {path}. Run `uv run export` first."
        )
    log.info("loading_model", path=str(path))
    return mlflow.sklearn.load_model(str(path))

def predict(model, patient: Patient) -> float:
    patient_dict = patient.model_dump()
    return float(model.predict_proba([patient_dict])[0, 1])

def main():
    configure_logging()
    model = load_model()
    sample_patient = Patient(
        age=49,
        sex="f",
        chestpaintype="nap",
        restingbp=160,
        cholesterol=180,
        fastingbs=0,
        restingecg="normal",
        maxhr=156,
        exerciseangina="n",
        oldpeak=1.0,
        st_slope="flat",
    )
    probability = predict(model, sample_patient)
    log.info("prediction_made", heart_disease_probability=round(probability, 4))
