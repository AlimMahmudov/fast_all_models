import streamlit as st
import requests

def check_telco():
    st.set_page_config(page_title="Telecom Churn Predictor", layout="centered")
    st.title("📊 Телеком")

    # URL твоего FastAPI
    api_url = 'http://127.0.0.1:8000/telecom/predict'

    # Располагаем все элементы последовательно в одну колонну
    gender = st.selectbox("Gender", ["Female", "Male"])
    SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])
    Partner = st.selectbox("Partner", ["Yes", "No"])
    Dependents = st.selectbox("Dependents", ["Yes", "No"])
    tenure = st.number_input("Tenure (months)", min_value=0, step=1, value=1)
    PhoneService = st.selectbox("Phone Service", ["Yes", "No"])
    MultipleLines = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
    InternetService = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    OnlineSecurity = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
    OnlineBackup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
    DeviceProtection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
    TechSupport = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
    StreamingTV = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
    StreamingMovies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])
    Contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    PaperlessBilling = st.selectbox("Paperless Billing", ["Yes", "No"])
    PaymentMethod = st.selectbox("Payment Method", [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ])
    MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0, step=0.1, value=29.85)
    TotalCharges = st.number_input("Total Charges", min_value=0.0, step=0.1, value=29.85)

    st.divider()

    # Формирование JSON для отправки
    data = {
        "gender": gender,
        "SeniorCitizen": SeniorCitizen,
        "Partner": Partner,
        "Dependents": Dependents,
        "tenure": tenure,
        "PhoneService": PhoneService,
        "MultipleLines": MultipleLines,
        "InternetService": InternetService,
        "OnlineSecurity": OnlineSecurity,
        "OnlineBackup": OnlineBackup,
        "DeviceProtection": DeviceProtection,
        "TechSupport": TechSupport,
        "StreamingTV": StreamingTV,
        "StreamingMovies": StreamingMovies,
        "Contract": Contract,
        "PaperlessBilling": PaperlessBilling,
        "PaymentMethod": PaymentMethod,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges": TotalCharges,
    }

    if st.button('🚀 Проверить клиента', use_container_width=True):
        try:
            with st.spinner('Анализируем данные...'):
                response = requests.post(api_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()
                prediction = result.get("predict")

                if prediction == "Останется":
                    st.success(f'Клиент **{prediction}**')
                else:
                    st.warning(f'Клиент**{prediction}**')
            else:
                st.error(f'Ошибка API: {response.status_code}. Проверьте бэкенд.')

        except requests.exceptions.ConnectionError:
            st.error('❌ Ошибка: FastAPI сервер не запущен (порт 8000).')
        except Exception as e:
            st.error(f'Произошла ошибка: {e}')