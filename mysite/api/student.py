import joblib
from fastapi import APIRouter
from mysite.database.schema import *
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

scaler_path = BASE_DIR / 'ml' / 'scaler_student.pkl'
model_path = BASE_DIR / 'ml' / 'model_student.pkl'

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)


student_router = APIRouter(prefix="/student", tags=["Student"])


@student_router.post('/predict/')
async def predict(student: StudentSchema):
    student_dict = student.dict()

    new_gender = student_dict.pop('gender')
    gender1or_0 = [
       1 if new_gender == 'male' else 0
    ]

    new_race = student_dict.pop('race_ethnicity')
    race1or_0 = [
        1 if new_race == 'group B' else 0,
        1 if new_race == 'group C' else 0,
        1 if new_race == 'group D' else 0,
        1 if new_race == 'group E' else 0,
    ]

    new_parent = student_dict.pop('parental_education')
    parent1or_0 = [
        1 if new_parent == "bachelor's degree" else 0,
        1 if new_parent == 'high school' else 0,
        1 if new_parent == "master's degree" else 0,
        1 if new_parent == 'some college' else 0,
        1 if new_parent == 'some high school' else 0,
    ]

    new_lunch = student_dict.pop('lunch')
    lunch1or_0 = [
        1 if new_lunch == "standard" else 0,
    ]

    new_test = student_dict.pop('test_preparation')
    test1or_0 = [
        1 if new_test == "none" else 0,
    ]

    features = list(student_dict.values()) + gender1or_0 + race1or_0 + parent1or_0 + lunch1or_0 + test1or_0

    scaled_data = scaler.transform([features])
    pred = model.predict(scaled_data)[0]
    return {'predict':  round(pred, 2)}

