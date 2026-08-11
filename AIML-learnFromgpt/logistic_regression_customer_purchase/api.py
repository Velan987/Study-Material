"""
uvicorn api:app --reload
Open
http://127.0.0.1:8000/docs
"""

from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel


PIPELINE_PATH = Path(
    "artifacts/customer_purchase_pipeline.joblib"
)

pipeline = None


@asynccontextmanager
async def lifespan(app):

    global pipeline

    pipeline = joblib.load(
        PIPELINE_PATH
    )

    yield


app = FastAPI(
    lifespan=lifespan
)


class Customer(BaseModel):

    age: int

    salary: float

    visits: int


@app.post("/predict")
def predict(customer: Customer):

    features = pd.DataFrame(
        [
            {
                "age": customer.age,
                "salary": customer.salary,
                "visits": customer.visits,
            }
        ]
    )

    probability = pipeline.predict_proba(
        features
    )[0][1]

    prediction = pipeline.predict(
        features
    )[0]

    return {
        "purchase_probability": round(
            float(probability),
            4,
        ),
        "will_buy": bool(prediction),
    }