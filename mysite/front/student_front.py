import streamlit as st
import requests


def check_student():
    st.title("🎓 Student")

    # URL твоего API
    api_url = 'http://127.0.0.1:8000/student/predict/'

    # Списки категорий
    races = ["group A", "group B", "group C", "group D", "group E"]
    educations = [
        "some high school", "high school", "some college",
        "associate's degree", "bachelor's degree", "master's degree"
    ]

    # --- ВСЕ ЭЛЕМЕНТЫ В ОДИН РЯД ВНИЗ ---

    gender = st.radio("Пол", ["male", "female"], horizontal=True)
    race = st.selectbox("Этнос / Группа", races)
    parent_edu = st.selectbox("Образование родителей", educations)
    lunch = st.radio("Тип питания", ["standard", "free/reduced"], horizontal=True)
    test_prep = st.radio("Подготовка к тестам", ["none", "completed"], horizontal=True)
    math_score = st.number_input("Балл по математике", 0, 100, 60)
    reading_score = st.number_input("Балл по чтению", 0, 100, 60)

    st.divider()

    # Формируем JSON
    data = {
        "gender": gender,
        "race_ethnicity": race,
        "parental_education": parent_edu,
        "lunch": lunch,
        "test_preparation": test_prep,
        "math_score": math_score,
        "reading_score": reading_score
    }

    if st.button('📈 Спрогнозировать результат', use_container_width=True):
        try:
            with st.spinner('Обработка данных...'):
                response = requests.post(api_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()
                prediction = result.get('predict')

                st.metric(label="Прогнозируемый итоговый балл", value=f"{prediction} / 100")

                if prediction >= 70:
                    st.success("Высокий потенциал успеха!")
                elif prediction >= 40:
                    st.warning("Средний результат.")
                else:
                    st.error("Низкий балл.")
            else:
                st.error(f"Ошибка сервера: {response.status_code}")

        except Exception as e:
            st.error(f"Произошла ошибка: {e}")