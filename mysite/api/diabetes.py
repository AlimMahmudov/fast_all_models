import joblib
from mysite.database.schema import *
from pathlib import Path
from fastapi import APIRouter

BASE_DIR = Path(__file__).resolve().parent.parent

scaler_path = BASE_DIR / 'ml' / 'scaler_diabetes.pkl'
model_path = BASE_DIR / 'ml' / 'model_diabetes.pkl'

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)

diabetes_router = APIRouter(prefix="/diabetes", tags=["Diabetes"])


@diabetes_router.post('/predict/')
async def predict(person: DiabetesPersonSchema):
    person_dict = person.dict()

    features = list(person_dict.values())

    scaler_data = scaler.transform([features])

    pred = model.predict(scaler_data)[0]
    proba = model.predict_proba(scaler_data)[0][1]

    return {
        'class': int(pred),
        'proba': round(float(proba), 2)
    }