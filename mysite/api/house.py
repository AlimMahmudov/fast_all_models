import joblib
from fastapi import APIRouter
from mysite.database.schema import *
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

scaler_path = BASE_DIR / 'ml' / 'scaler_house.pkl'
model_path = BASE_DIR / 'ml' / 'model_house.pkl'

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)


house_router = APIRouter(prefix="/house", tags=["House"])


@house_router.post('/')
async def predict_price(house: HousePredictSchema):
    house_dict = house.dict()

    new_neighborhood = house_dict.pop('Neighborhood')

    # Список районов (One-Hot Encoding)
    neighborhoods = [
        'Blueste', 'BrDale', 'BrkSide', 'ClearCr', 'CollgCr', 'Crawfor',
        'Edwards', 'Gilbert', 'IDOTRR', 'MeadowV', 'Mitchel', 'NAmes',
        'NPkVill', 'NWAmes', 'NoRidge', 'NridgHt', 'OldTown', 'SWISU',
        'Sawyer', 'SawyerW', 'Somerst', 'StoneBr', 'Timber', 'Veenker'
    ]

    new_neighborhood1_0 = [1 if new_neighborhood == n else 0 for n in neighborhoods]

    # Сбор признаков
    features = list(house_dict.values()) + new_neighborhood1_0

    # Теперь scaler — это действительно StandardScaler, а model — LinearRegression
    scaler_data = scaler.transform([features])
    pred = model.predict(scaler_data)[0]

    return {'Price': round(float(pred), 2)}