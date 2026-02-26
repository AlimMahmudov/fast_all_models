import streamlit as st
import requests

def check_avocado():
    st.set_page_config(page_title="Avocado", page_icon="🥑")
    st.title("🥑 Avocado")

    # URL вашего API
    api_url = 'http://127.0.0.1:8000/avocado/predict'

    # Ввод данных строго в один ряд вниз (согласно вашему порядку в JSON)
    with st.container():
        firmness = st.slider("Твердость (Firmness)", 1, 20, 14)
        hue = st.number_input("Оттенок (Hue)", 0, 360, 19)
        saturation = st.number_input("Насыщенность (Saturation)", 0, 100, 40)
        brightness = st.number_input("Яркость (Brightness)", 0, 100, 26)
        color_category = st.selectbox("Категория цвета (Color Category)",
                                      ["ripe", "green", "dark green", "purple"])
        sound_db = st.slider("Звук при постукивании (Sound dB)", 10, 100, 34)
        weight_g = st.number_input("Вес (Weight g)", 50, 1000, 175)
        size_cm3 = st.number_input("Объем (Size cm3)", 50, 1000, 261)

    st.markdown("---")

    # Кнопка во всю ширину
    if st.button('🎯 Классифицировать спелость', use_container_width=True):
        data = {
            "firmness": firmness,
            "hue": hue,
            "saturation": saturation,
            "brightness": brightness,
            "color_category": color_category,
            "sound_db": sound_db,
            "weight_g": weight_g,
            "size_cm3": size_cm3
        }

        try:
            with st.spinner('Анализ данных...'):
                response = requests.post(api_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()
                # Извлекаем данные (приводим к нижнему регистру для надежности)
                class_name = str(result.get("class_name", "unknown")).lower()
                proba = result.get("proba", 0.0)

                # 1. Сначала выводим вероятность
                st.write(f"Уверенность модели: **{proba * 100:.1f}%**")
                st.progress(proba)

                # 2. Логика цвета: Положительный (ripe/firm-ripe) всегда ЗЕЛЕНЫЙ
                if class_name in ["ripe", "firm-ripe", "positive"]:
                    st.success(f"### Статус: {class_name.upper()}")
                    st.write("Плод готов к употреблению (Положительный результат).")
                elif class_name == "breaking":
                    st.warning(f"### Статус: {class_name.upper()}")
                    st.write("Почти готово, нужно подождать.")
                else:
                    # Отрицательный/Неспелое - красным или синим
                    st.error(f"### Статус: {class_name.upper()}")
                    st.write("Плод еще не созрел (Отрицательный результат).")
            else:
                st.error(f"Ошибка API: {response.status_code}")

        except Exception as e:
            st.error(f"Ошибка подключения: {e}")

if __name__ == "__main__":
    check_avocado()