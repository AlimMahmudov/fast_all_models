import streamlit as st
import requests


def check_diabetes():
    st.set_page_config(page_title="Diabetes Checker", page_icon="🩺")

    st.title('🩺 Diabetes')

    diabet_url = 'http://127.0.0.1:8000/diabetes/predict/'

    with st.container():
        Pregnancies = st.slider('Количество беременностей (Pregnancies)', 0, 20, 0)
        Glucose = st.number_input('Глюкоза (Glucose, mg/dL)', 0.0, 200.0, 100.0)
        BloodPressure = st.number_input('Давление (Blood Pressure, mm Hg)', 0.0, 190.0, 70.0)
        SkinThickness = st.number_input('Толщина складки кожи (Skin Thickness, mm)', 0.0, 100.0, 20.0)
        Insulin = st.number_input('Инсулин (Insulin, mu U/ml)', 0.0, 900.0, 80.0)
        BMI = st.number_input('Индекс массы тела (BMI)', 0.0, 100.0, 25.0)
        DiabetesPedigreeFunction = st.number_input('Родословная диабета (Pedigree Function)', 0.0, 2.5, 0.5)
        Age = st.slider('Возраст (Age)', 0, 120, 30)

    st.markdown("---")

    if st.button('🚀 Запустить проверку', use_container_width=True):
        data = {
            'Pregnancies': Pregnancies,
            'Glucose': Glucose,
            'BloodPressure': BloodPressure,
            'SkinThickness': SkinThickness,
            'Insulin': Insulin,
            'BMI': BMI,
            'DiabetesPedigreeFunction': DiabetesPedigreeFunction,
            'Age': Age
        }

        try:
            with st.spinner('Считаем данные...'):
                response = requests.post(diabet_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()
                # Предполагаем, что API возвращает "Positive"/"Negative" или 1/0
                prediction = result.get("prediction")
                probability = result.get("proba", 0.0)

                # Вывод вероятности
                st.write(f"Вероятность риска: **{probability * 100:.1f}%**")
                st.progress(probability)

                # Логика отображения: Положительный = Зеленый (st.success)
                if prediction == "Positive" or prediction == 1 or probability > 0.5:
                    st.success(f"### Результат: Положительный")
                    st.balloons()
                else:
                    st.error(f"### Результат: Отрицательный")

            else:
                st.error(f"Ошибка сервера: {response.status_code}")

        except Exception as e:
            st.error(f"Ошибка подключения: {e}")


if __name__ == "__main__":
    check_diabetes()