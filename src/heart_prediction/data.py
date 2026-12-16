import pandas as pd
import structlog
from heart_prediction import config

log = structlog.get_logger()

def load_data(path=config.DATA_PATH):
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. Put heart.csv in the data/ folder."
        )
    df = pd.read_csv(path)
    log.info("data_loaded", rows=len(df), columns=df.shape[1])
    return df

def clean_data(df):
    df = df.copy()
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    text_columns = list(df.select_dtypes(include=["object", "string"]).columns)
    for c in text_columns:
        df[c] = df[c].str.lower().str.replace(" ", "_")

    df["restingbp"] = df["restingbp"].replace(0, df["restingbp"].median())
    df["cholesterol"] = df["cholesterol"].replace(0, df["cholesterol"].median())

    log.info("data_cleaned", rows=len(df), disease_rate=round(float(df[config.TARGET].mean()), 3))
    return df
