import streamlit as st
import requests

def check_house():
    st.title("🏡 House")

    # URL твоего API (FastAPI должен быть запущен на порту 8000)
    api_url = 'http://127.0.0.1:8000/house/'

    # Список районов (Neighborhoods) для выбора
    neighborhoods_list = [
        'Blueste', 'BrDale', 'BrkSide', 'ClearCr', 'CollgCr', 'Crawfor',
        'Edwards', 'Gilbert', 'IDOTRR', 'MeadowV', 'Mitchel', 'NAmes',
        'NPkVill', 'NWAmes', 'NoRidge', 'NridgHt', 'OldTown', 'SWISU',
        'Sawyer', 'SawyerW', 'Somerst', 'StoneBr', 'Timber', 'Veenker'
    ]

    # Ввод данных в одну колонну
    GrLivArea = st.number_input("Жилая площадь (кв. футы)", min_value=300, max_value=10000, value=1500)
    YearBuilt = st.number_input("Год постройки", min_value=1800, max_value=2026, value=2000)
    OverallQual = st.slider("Общее качество (1 - очень плохо, 10 - отлично)", 1, 10, 5)
    GarageCars = st.number_input("Вместимость гаража (кол-во машин)", min_value=0, max_value=5, value=2)
    TotalBsmtSF = st.number_input("Площадь подвала (кв. футы)", min_value=0, max_value=5000, value=1000)
    FullBath = st.selectbox("Количество ванных комнат", [0, 1, 2, 3, 4])
    Neighborhood = st.selectbox("Район города", neighborhoods_list)

    st.divider()

    # Формируем данные для отправки в FastAPI
    data = {
        "GrLivArea": GrLivArea,
        "YearBuilt": YearBuilt,
        "GarageCars": GarageCars,
        "TotalBsmtSF": TotalBsmtSF,
        "FullBath": FullBath,
        "OverallQual": OverallQual,
        "Neighborhood": Neighborhood
    }

    if st.button('💰 Рассчитать стоимость', use_container_width=True):
        try:
            with st.spinner('Анализируем рынок недвижимости...'):
                response = requests.post(api_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()
                price = result.get("Price")

                # Красивый вывод результата
                st.metric(label="Прогнозная стоимость объекта", value=f"${price:,.2f}")
                st.success(f"Ориентировочная цена дома в районе {Neighborhood} составляет **${price:,.2f}**")

            else:
                st.error(f"Ошибка API: {response.status_code}. Проверьте бэкенд.")

        except requests.exceptions.ConnectionError:
            st.error("❌ Не удалось подключиться к FastAPI. Убедитесь, что запущен `main.py`.")
        except Exception as e:
            st.error(f"Произошла ошибка: {e}")