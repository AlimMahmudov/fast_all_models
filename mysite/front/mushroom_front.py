import streamlit as st
import requests

def check_mushroom():
    st.set_page_config(page_title="Mushroom", page_icon="🍄")
    st.title("🍄 Mushroom")
    st.markdown("---")

    api_url = 'http://127.0.0.1:8000/mushroom/predict'

    # Ввод данных строго в один ряд вниз
    with st.container():
        # Список полей и их значений по умолчанию (как в вашем успешном JSON тесте)
        cap_shape = st.selectbox("Cap Shape", ['x', 'b', 'c', 'f', 'k', 's'])
        cap_surface = st.selectbox("Cap Surface", ['s', 'g', 'f', 'y'])
        cap_color = st.selectbox("Cap Color", ['n', 'b', 'c', 'g', 'r', 'p', 'u', 'w', 'y'])
        bruises = st.selectbox("Bruises", ['t', 'f'])
        odor = st.selectbox("Odor", ['p', 'a', 'l', 'c', 'y', 'f', 'm', 'n', 's'])
        gill_attachment = st.selectbox("Gill Attachment", ['f', 'a', 'd', 'n'])
        gill_spacing = st.selectbox("Gill Spacing", ['c', 'w', 'd'])
        gill_size = st.selectbox("Gill Size", ['n', 'b'])
        gill_color = st.selectbox("Gill Color", ['k', 'n', 'b', 'h', 'g', 'r', 'o', 'p', 'u', 'w', 'y'])
        stalk_shape = st.selectbox("Stalk Shape", ['e', 't'])
        stalk_root = st.selectbox("Stalk Root", ['e', 'b', 'c', 'r', 'z'])
        stalk_surface_above_ring = st.selectbox("Stalk Surface Above Ring", ['s', 'f', 'k', 'y'])
        stalk_surface_below_ring = st.selectbox("Stalk Surface Below Ring", ['s', 'f', 'k', 'y'])
        stalk_color_above_ring = st.selectbox("Stalk Color Above Ring", ['w', 'b', 'c', 'g', 'n', 'o', 'p', 'e', 'y'])
        stalk_color_below_ring = st.selectbox("Stalk Color Below Ring", ['w', 'b', 'c', 'g', 'n', 'o', 'p', 'e', 'y'])
        veil_color = st.selectbox("Veil Color", ['w', 'n', 'o', 'y'])
        ring_number = st.selectbox("Ring Number", ['o', 't', 'n'])
        ring_type = st.selectbox("Ring Type", ['p', 'e', 'f', 'l', 'n', 'z'])
        spore_print_color = st.selectbox("Spore Print Color", ['k', 'n', 'b', 'h', 'r', 'o', 'u', 'w', 'y'])
        population = st.selectbox("Population", ['s', 'a', 'c', 'n', 'v', 'y'])
        habitat = st.selectbox("Habitat", ['u', 'g', 'l', 'm', 'p', 'w', 'd'])

    st.markdown("---")

    if st.button('🎯 Проверить гриб', use_container_width=True):
        # Формируем JSON ровно так, как вы отправляли в Swagger (без префиксов _)
        data = {
            "cap_shape": cap_shape,
            "cap_surface": cap_surface,
            "cap_color": cap_color,
            "bruises": bruises,
            "odor": odor,
            "gill_attachment": gill_attachment,
            "gill_spacing": gill_spacing,
            "gill_size": gill_size,
            "gill_color": gill_color,
            "stalk_shape": stalk_shape,
            "stalk_root": stalk_root,
            "stalk_surface_above_ring": stalk_surface_above_ring,
            "stalk_surface_below_ring": stalk_surface_below_ring,
            "stalk_color_above_ring": stalk_color_above_ring,
            "stalk_color_below_ring": stalk_color_below_ring,
            "veil_color": veil_color,
            "ring_number": ring_number,
            "ring_type": ring_type,
            "spore_print_color": spore_print_color,
            "population": population,
            "habitat": habitat
        }

        try:
            with st.spinner('Анализ...'):
                response = requests.post(api_url, json=data, timeout=10)

            if response.status_code == 200:
                result = response.json()
                answer = result.get("answer", "Unknown")

                # Зеленый для Approved
                if answer == "Approved":
                    st.success(f"### Результат: {answer.upper()}")
                    st.write("Гриб безопасен для употребления.")
                else:
                    st.error(f"### Результат: {answer.upper()}")
                    st.write("Гриб ядовит! Не употреблять.")
            else:
                st.error(f"Ошибка API: {response.status_code}")
                st.text(response.text)

        except Exception as e:
            st.error(f"Ошибка связи: {e}")

if __name__ == "__main__":
    check_mushroom()