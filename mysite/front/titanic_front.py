import streamlit as st
import requests


def check_titanic():
    st.title("🚢 Titanic")

    # URL твоего API
    api_url = 'http://127.0.0.1:8000/titanic/predict'

    # --- ВВОД ДАННЫХ В ОДИН РЯД ВНИЗ (БЕЗ ФОРМЫ И БОРДЕРА) ---

    # Личные данные
    sex = st.radio("Пол", ["female", "male"], horizontal=True)
    # age = st.slider("Возраст", 0.0, 100.0, 25.0)
    age = st.number_input("Возраст", min_value=0, value=0)

    # Параметры поездки
    pclass = st.selectbox("Класс каюты", [1, 2, 3], help="1 — элита, 2 — средний, 3 — эконом")
    embarked = st.selectbox("Порт посадки", ["C", "S", "Q"],
                            format_func=lambda x: "Cherbourg (C)" if x == "C" else (
                                "Southampton (S)" if x == "S" else "Queenstown (Q)"))

    fare = st.number_input("Цена билета (Fare)", min_value=0.0, value=32.0)

    # Семья
    sibsp = st.number_input("Кол-во братьев/сестер/супругов", min_value=0, value=0)
    parch = st.number_input("Кол-во родителей/детей", min_value=0, value=0)

    st.divider()

    # Кнопка теперь обычная, без привязки к форме
    if st.button("🚀 Предсказать судьбу", use_container_width=True):
        # Порядок данных для TitanicSchema
        data = {
            "Embarked": embarked,
            "Fare": fare,
            "Parch": parch,
            "SibSp": sibsp,
            "Age": age,
            "Sex": sex,
            "Pclass": pclass
        }

        try:
            with st.spinner('Анализируем списки пассажиров...'):
                response = requests.post(api_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()
                prediction = result.get('predict')

                if prediction == 1:
                    st.balloons()
                    st.success("### Результат: ПАССАЖИР ВЫЖИЛ! 🎉")
                else:
                    st.error("### Результат: ПАССАЖИР НЕ ВЫЖИЛ 🌊")
            else:
                st.error(f"Ошибка API: {response.status_code}")

        except Exception as e:
            st.error(f"Ошибка соединения: {e}")