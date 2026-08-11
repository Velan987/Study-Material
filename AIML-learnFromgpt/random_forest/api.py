
from contextlib import asynccontextmanager
from pathlib import Path
import joblib,pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

pipeline=None

@asynccontextmanager
async def lifespan(app):
    global pipeline
    pipeline=joblib.load(Path("artifacts/employee_attrition.joblib"))
    yield

app=FastAPI(lifespan=lifespan)

class Employee(BaseModel):
    age:int
    salary:float
    years_at_company:int
    satisfaction:int
    overtime:str

@app.post("/predict")
def predict(emp:Employee):
    df=pd.DataFrame([emp.model_dump()])
    prob=float(pipeline.predict_proba(df)[0][1])
    pred=bool(pipeline.predict(df)[0])
    return {
        "leave_probability": round(prob,4),
        "will_leave": pred
    }
