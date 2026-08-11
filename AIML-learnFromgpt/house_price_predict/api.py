from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd

from fastapi import (
    FastAPI,
    HTTPException,
)
from pydantic import (
    BaseModel,
    Field,
)


PIPELINE_PATH = Path(
    "artifacts/"
    "house_price_pipeline.joblib"
)

pipeline = None


# ---------------------------------------------
# Load model once during application startup
# ---------------------------------------------

@asynccontextmanager
async def lifespan(
    app: FastAPI
):
    global pipeline

    if not PIPELINE_PATH.exists():
        raise RuntimeError(
            "Pipeline not found. "
            "Run train.py first."
        )

    print("Loading ML pipeline...")

    pipeline = joblib.load(
        PIPELINE_PATH
    )

    print(
        "ML pipeline loaded successfully."
    )

    yield

    print(
        "Application shutting down."
    )


app = FastAPI(
    title="House Price Prediction API",
    description=(
        "Predict house prices using "
        "size, bedrooms, age and city."
    ),
    version="1.0.0",
    lifespan=lifespan,
)


# ---------------------------------------------
# Request
# ---------------------------------------------

class HouseRequest(BaseModel):

    size: float = Field(
        gt=0,
        description=(
            "House size in square feet"
        ),
        examples=[1600],
    )

    bedrooms: int = Field(
        gt=0,
        le=20,
        description=(
            "Number of bedrooms"
        ),
        examples=[3],
    )

    age: float = Field(
        ge=0,
        le=200,
        description=(
            "House age in years"
        ),
        examples=[4],
    )

    city: str = Field(
        min_length=1,
        max_length=100,
        description="City name",
        examples=["Hyderabad"],
    )


# ---------------------------------------------
# Response
# ---------------------------------------------

class PredictionResponse(BaseModel):

    predicted_price: float

    unit: str = "Lakhs"


# ---------------------------------------------
# Root endpoint
# ---------------------------------------------

@app.get("/")
def root():

    return {
        "message": (
            "House Price Prediction API"
        )
    }


# ---------------------------------------------
# Health endpoint
# ---------------------------------------------

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "model_loaded": (
            pipeline is not None
        ),
    }


# ---------------------------------------------
# Predict endpoint
# ---------------------------------------------

@app.post(
    "/predict",
    response_model=PredictionResponse,
)
def predict_house_price(
    request: HouseRequest,
):

    if pipeline is None:
        raise HTTPException(
            status_code=503,
            detail=(
                "Prediction model "
                "is not available."
            ),
        )

    # Important:
    # Column names must match
    # training feature names.

    features = pd.DataFrame(
        [
            {
                "size": request.size,
                "bedrooms": request.bedrooms,
                "age": request.age,
                "city": request.city.strip(),
            }
        ]
    )

    prediction = pipeline.predict(
        features
    )[0]

    return PredictionResponse(
        predicted_price=round(
            float(prediction),
            2,
        )
    )