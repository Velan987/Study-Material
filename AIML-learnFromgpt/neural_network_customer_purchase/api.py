"""
uvicorn api:app --reload
http://127.0.0.1:8000/docs

{
  "age": 36,
  "salary": 11,
  "visits": 7
}

when the api starts
PurchaseModel()
      ↓
Create network structure
      ↓
Load model.pth
      ↓
Learned weights restored
      ↓
Load scaler
      ↓
Keep everything in RAM

then
POST /predict
      ↓
Validate input
      ↓
Same scaler.transform()
      ↓
Tensor
      ↓
Neural Network
      ↓
Raw logit
      ↓
Sigmoid
      ↓
Probability
      ↓
Threshold
      ↓
Final class
"""

from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import numpy as np
import torch

from fastapi import FastAPI
from pydantic import BaseModel, Field

from model import PurchaseModel


MODEL_PATH = Path(
    "artifacts/model.pth"
)

SCALER_PATH = Path(
    "artifacts/scaler.joblib"
)


model = None
scaler = None


@asynccontextmanager
async def lifespan(app: FastAPI):

    global model
    global scaler

    model = PurchaseModel()
    # this method is from inherited nn.Module class
    model.load_state_dict(
        torch.load(
            MODEL_PATH,
            map_location="cpu",
        )
    )

    model.eval()

    scaler = joblib.load(
        SCALER_PATH
    )

    print(
        "Model and scaler loaded."
    )

    yield


app = FastAPI(
    title="Customer Purchase Neural Network",
    lifespan=lifespan,
)


class CustomerRequest(BaseModel):

    age: float = Field(
        gt=0
    )

    salary: float = Field(
        gt=0
    )

    visits: float = Field(
        ge=0
    )


@app.get("/health")
def health():

    return {
        "status": "ok"
    }


@app.post("/predict")
def predict(
    customer: CustomerRequest
):

    features = np.array(
        [
            [
                customer.age,
                customer.salary,
                customer.visits,
            ]
        ],
        dtype=np.float32,
    )

    # Same scaler used during training
    scaled = scaler.transform(
        features
    )

    tensor = torch.tensor(
        scaled,
        dtype=torch.float32,
    )

    with torch.no_grad():

        logit = model(
            tensor
        )

        probability = torch.sigmoid(
            logit
        ).item()

    return {
        "purchase_probability": round(
            probability,
            4,
        ),
        "will_buy": (
            probability >= 0.5
        ),
    }