import streamlit as st

st.set_page_config(page_title="SmartFarm P7", layout="wide")

st.title("SmartFarm P7 — цифровая модель")
st.markdown("Интерактивная модель вертикальной фермы (М1–М4).")

st.iframe(
    "https://ваш-логин.github.io/smartfarm-p7/",  # ссылка из маршрута 1
    height=900,
)
