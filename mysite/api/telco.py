import joblib
from mysite.database.schema import TelecomSchema # Убедитесь, что импорт верный
from pathlib import Path
from fastapi import APIRouter
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

# 1. Сначала определяем ПУТИ к файлам
scaler_path = BASE_DIR / 'ml' / 'scaler_telco.pkl'
model_path = BASE_DIR / 'ml' / 'model_telco.pkl'

# 2. ЗАГРУЖАЕМ реальные объекты из этих файлов
# Без joblib.load() вы пытаетесь вызвать .transform() у строки пути!
scaler = joblib.load(scaler_path)
model = joblib.load(model_path)

telco_router = APIRouter(prefix="/telecom", tags=["Telecom"])

@telco_router.post('/predict')
async def predict(telecom: TelecomSchema):
    # Список признаков СТРОГО по вашему Index
    expected_columns = [
        'SeniorCitizen', 'tenure', 'MonthlyCharges', 'TotalCharges',
        'gender_Male', 'Partner_Yes', 'Dependents_Yes', 'PhoneService_Yes',
        'MultipleLines_No phone service', 'MultipleLines_Yes',
        'InternetService_Fiber optic', 'InternetService_No',
        'OnlineSecurity_No internet service', 'OnlineSecurity_Yes',
        'OnlineBackup_No internet service', 'OnlineBackup_Yes',
        'DeviceProtection_No internet service', 'DeviceProtection_Yes',
        'TechSupport_No internet service', 'TechSupport_Yes',
        'StreamingTV_No internet service', 'StreamingTV_Yes',
        'StreamingMovies_No internet service', 'StreamingMovies_Yes',
        'Contract_One year', 'Contract_Two year', 'PaperlessBilling_Yes',
        'PaymentMethod_Credit card (automatic)',
        'PaymentMethod_Electronic check', 'PaymentMethod_Mailed check'
    ]

    # Создаем DataFrame из нулей
    df_final = pd.DataFrame(0, index=[0], columns=expected_columns)

    # Заполнение числовых полей
    df_final['SeniorCitizen'] = telecom.SeniorCitizen
    df_final['tenure'] = telecom.tenure
    df_final['MonthlyCharges'] = telecom.MonthlyCharges
    df_final['TotalCharges'] = telecom.TotalCharges

    # Заполнение бинарных полей
    if telecom.gender == 'Male': df_final['gender_Male'] = 1
    if telecom.Partner == 'Yes': df_final['Partner_Yes'] = 1
    if telecom.Dependents == 'Yes': df_final['Dependents_Yes'] = 1
    if telecom.PhoneService == 'Yes': df_final['PhoneService_Yes'] = 1
    if telecom.PaperlessBilling == 'Yes': df_final['PaperlessBilling_Yes'] = 1

    # Категории
    if telecom.MultipleLines == 'No phone service': df_final['MultipleLines_No phone service'] = 1
    elif telecom.MultipleLines == 'Yes': df_final['MultipleLines_Yes'] = 1

    if telecom.InternetService == 'Fiber optic': df_final['InternetService_Fiber optic'] = 1
    elif telecom.InternetService == 'No': df_final['InternetService_No'] = 1

    if telecom.Contract == 'One year': df_final['Contract_One year'] = 1
    elif telecom.Contract == 'Two year': df_final['Contract_Two year'] = 1

    if telecom.PaymentMethod == 'Credit card (automatic)': df_final['PaymentMethod_Credit card (automatic)'] = 1
    elif telecom.PaymentMethod == 'Electronic check': df_final['PaymentMethod_Electronic check'] = 1
    elif telecom.PaymentMethod == 'Mailed check': df_final['PaymentMethod_Mailed check'] = 1

    # Авто-заполнение сервисов
    services = ['OnlineSecurity', 'OnlineBackup', 'DeviceProtection',
                'TechSupport', 'StreamingTV', 'StreamingMovies']

    for service in services:
        val = getattr(telecom, service)
        if val == 'No internet service':
            df_final[f'{service}_No internet service'] = 1
        elif val == 'Yes':
            df_final[f'{service}_Yes'] = 1

    # ТЕПЕРЬ scaler — это объект с методом .transform()
    scaled_data = scaler.transform(df_final[expected_columns])
    pred = model.predict(scaled_data)[0]

    return {"predict": "Уйдет" if pred == 1 else "Останется"}