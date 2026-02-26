import joblib
from mysite.database.schema import *
from pathlib import Path
from fastapi import APIRouter


BASE_DIR = Path(__file__).resolve().parent.parent

scaler_path = BASE_DIR / 'ml' / 'scaler_avocado.pkl'
model_path = BASE_DIR / 'ml' / 'model_avocado.pkl'

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)

avocado_router = APIRouter(prefix="/avocado", tags=["Avocado"])

inverse_mapping = {
    1: "hard",
    2: "pre-conditioned",
    3: "breaking",
    4: "firm-ripe",
    5: "ripe"
}

@avocado_router.post("/predict")
async def predict(person: AvocadoSchema):
    person_dict = person.dict()

    new_color_category = person_dict.pop('color_category')

    color_category1_0 = [
        1 if new_color_category == 'dark green' else 0,
        1 if new_color_category == 'green' else 0,
        1 if new_color_category == 'purple' else 0
    ]

    features = list(person_dict.values()) + color_category1_0

    scaler_data = scaler.transform([features])

    pred = model.predict(scaler_data)[0]
    proba = model.predict_proba(scaler_data)[0].max()

    return {
        "class_id": int(pred),
        "class_name": inverse_mapping.get(int(pred), "unknown"),
        "proba": round(float(proba), 3)
    }







