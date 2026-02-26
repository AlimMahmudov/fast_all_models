import streamlit as st
import requests


def check_bank():
    st.title("🏦 Bank")

    # URL твоего API (убедись, что FastAPI запущен на 8000 порту)
    api_url = 'http://127.0.0.1:8000/bank/predict/'

    # Поля ввода в одну колонну
    person_age = st.number_input("Возраст клиента", min_value=18, max_value=100, value=25)
    person_income = st.number_input("Годовой доход ($)", min_value=0.0, step=1000.0, value=50000.0)
    person_emp_exp = st.number_input("Стаж работы (лет)", min_value=0, max_value=50, value=3)
    person_home_ownership = st.selectbox("Тип владения жильем", ["RENT", "OWN", "MORTGAGE", "OTHER"])
    loan_amnt = st.number_input("Сумма кредита ($)", min_value=0.0, step=500.0, value=10000.0)
    loan_int_rate = st.number_input("Процентная ставка (%)", min_value=0.0, max_value=100.0, step=0.1, value=11.0)
    credit_score = st.number_input("Кредитный рейтинг (Score)", min_value=300, max_value=900, value=650)

    st.divider()

    # Формируем JSON
    data = {
        "person_age": person_age,
        "person_income": person_income,
        "person_emp_exp": person_emp_exp,
        "person_home_ownership": person_home_ownership,
        "loan_amnt": loan_amnt,
        "loan_int_rate": loan_int_rate,
        "credit_score": credit_score
    }

    if st.button('🚀 Проверить одобрение', use_container_width=True):
        try:
            with st.spinner('Считаем риски...'):
                response = requests.post(api_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()

                # Обработка ответа
                prediction = result.get("class")
                probability = result.get("proba")

                st.subheader(f"Результат: {prediction}")

                # Визуализация вероятности
                st.write(f"Вероятность дефолта (риска): **{probability * 100}%**")
                st.progress(probability)

                if prediction == "Одобрено":
                    st.success("Клиент надежен.")
                else:
                    st.error("Высокий риск отказа.")
            else:
                st.error(f"Ошибка API: {response.status_code}")

        except requests.exceptions.ConnectionError:
            st.error("❌ Не удалось подключиться к FastAPI. Проверь, запущен ли main.py")
        except Exception as e:
            st.error(f"Произошла ошибка: {e}")