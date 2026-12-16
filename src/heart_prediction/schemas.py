from typing import Literal
from pydantic import BaseModel, Field

class Patient(BaseModel):
    age: int = Field(gt=0, le=120)
    sex: Literal["m", "f"]
    chestpaintype: Literal["ata", "nap", "asy", "ta"]
    restingbp: int = Field(gt=0)
    cholesterol: int = Field(gt=0)
    fastingbs: Literal[0, 1]
    restingecg: Literal["normal", "st", "lvh"]
    maxhr: int = Field(gt=0)
    exerciseangina: Literal["y", "n"]
    oldpeak: float = Field(ge=-5.0, le=10.0)
    st_slope: Literal["up", "flat", "down"]

class Prediction(BaseModel):
    heart_disease_probability: float
    heart_disease: bool
