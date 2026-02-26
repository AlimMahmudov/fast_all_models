import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if ROOT not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from mysite.front.house_front import check_house
from mysite.front.bank_front import check_bank
from mysite.front.diabetes_front import check_diabetes
from mysite.front.telco_front import check_telco
from mysite.front.avocado_front import check_avocado
from mysite.front.student_front import check_student
from mysite.front.titanic_front import check_titanic
from mysite.front.mushroom_front import check_mushroom


with st.sidebar:
    name = st.radio('ML models:', ['Info', 'Student', 'Titanic', 'House', 'Bank', 'Diabetes',
                                   'Avocado', 'Mushroom', 'Telco'])

if name == 'Info':
    st.title('Welcome to ML models')

    st.markdown("""
    * **🎓 Student** — Прогноз баллов студента.
    * **🚢 Titanic** — Шансы на выживание пассажира.
    * **🏡 House** — Расчет стоимости недвижимости.
    * **🏦 Bank** — Кредитный скоринг (одобрение займа).
    * **🩺 Diabetes** — Диагностика риска диабета.
    * **🥑 Avocado** — Определение спелости плода.
    * **🍄 Mushroom** — Проверка гриба на съедобность.
    * **📞 Telco** — Прогноз оттока клиентов связи.
    """)


elif name == 'Student':
    check_student()

elif name == 'Titanic':
    check_titanic()

elif name == 'House':
    check_house()

elif name == 'Bank':
    check_bank()

elif name == 'Diabetes':
    check_diabetes()

elif name == 'Avocado':
    check_avocado()

elif name == 'Mushroom':
    check_mushroom()

elif name == 'Telco':
    check_telco()