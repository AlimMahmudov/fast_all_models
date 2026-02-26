from pathlib import Path
import joblib
from fastapi import APIRouter
from mysite.database.schema import BankPredictSchema

# 1. Настройка путей (чтобы main.py видел файлы внутри папки Bank)
BASE_DIR = Path(__file__).resolve().parent.parent

scaler_path = BASE_DIR / 'ml' / 'scaler_bank.pkl'
model_path = BASE_DIR / 'ml' / 'model_bank.pkl'

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)

bank_router = APIRouter(prefix="/bank", tags=["Bank"])


@bank_router.post('/predict/')
async def predict(person: BankPredictSchema):
    person_dict = person.dict()

    # 2. Извлекаем категориальный признак
    new_home = person_dict.pop('person_home_ownership')

    # 3. Правильное One-Hot кодирование 
    # ВНИМАНИЕ: Проверьте порядок категорий, который был при обучении!
    # Обычно это: OTHER, OWN, RENT (MORTGAGE уходит в baseline, если его нет в списке)
    home_ownership1_0 = [
        1 if new_home == 'OTHER' else 0,
        1 if new_home == 'OWN' else 0,
        1 if new_home == 'RENT' else 0
    ]

    # 4. Собираем признаки
    # Порядок должен быть: age, income, exp, amnt, rate, score + home_encoded
    features = list(person_dict.values()) + home_ownership1_0

    # 5. Масштабирование и предсказание
    # Оборачиваем в [features], так как скейлер ждет 2D массив
    try:
        scaler_data = scaler.transform([features])
        pred = model.predict(scaler_data)[0]
        proba = model.predict_proba(scaler_data)[0][1]

        return {
            'class': "Одобрено" if bool(pred) else "Отказ", 
            'proba': round(proba, 2)
        }
    except ValueError as e:
        return {"error": f"Ошибка размерности: {str(e)}. Проверьте количество признаков."}