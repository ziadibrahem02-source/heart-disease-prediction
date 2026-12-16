from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "heart.csv"
MODEL_DIR = PROJECT_ROOT / "model"

TARGET = "heartdisease"
NUMERICAL = ["age", "restingbp", "cholesterol", "fastingbs", "maxhr", "oldpeak"]
CATEGORICAL = ["sex", "chestpaintype", "restingecg", "exerciseangina", "st_slope"]

TEST_SIZE = 0.2
RANDOM_STATE = 42
THRESHOLD = 0.5
C_VALUES = [1.0, 0.1, 0.01]
MAX_DEPTHS = [3, 6, None]
RF_ESTIMATORS = [50, 100]

TRACKING_URI = f"sqlite:///{(PROJECT_ROOT / 'mlflow.db').as_posix()}"
EXPERIMENT_NAME = "heart-prediction"
MODEL_NAME = "heart-model"
MODEL_ALIAS = "champion"
