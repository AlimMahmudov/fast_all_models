import joblib
from fastapi import APIRouter
from mysite.database.schema import *
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

scaler_path = BASE_DIR / 'ml' / 'scaler_titanic.pkl'
model_path = BASE_DIR / 'ml' / 'model_titanic.pkl'

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)

titanic_router = APIRouter(prefix="/titanic", tags=["Titanic"])


@titanic_router.post('/predict')
async def predict(titanic: TitanicSchema):
    titanic_dict = titanic.dict()

    # Берем категориальные признаки
    new_embarked = titanic_dict.pop('Embarked')
    new_sex = titanic_dict.pop('Sex')

    # Формируем фичи в том порядке, который использовался при обучении
    features = [
        titanic_dict['Pclass'],
        1 if new_sex == 'female' else 0,  # Sex
        titanic_dict['Age'],
        titanic_dict['SibSp'],
        titanic_dict['Parch'],
        titanic_dict['Fare'],
        1 if new_embarked == 'Q' else 0,  # Embarked_Q
        1 if new_embarked == 'S' else 0   # Embarked_S
    ]

    scaled_data = scaler.transform([features])
    pred = int(model.predict(scaled_data)[0])

    # Возвращаем более читаемый результат
    return {
        "predict": pred,
        "Survived": "Alive" if pred == 1 else "Dead"
    }