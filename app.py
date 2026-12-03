import streamlit as st

st.set_page_config(
    page_title="Calculadora de Edad de Mascotas",
    page_icon="🐾",
    layout="centered",
)

st.title("🐾 Calculadora de Edad de Mascotas")
st.write(
    "Estima la edad equivalente en años humanos para **perros** y **gatos**."
)

opcion_mascota = st.radio(
    "Selecciona el tipo de mascota",
    options=["Perro", "Gato"],
    horizontal=True,
)
mascota_key = "perro" if opcion_mascota == "Perro" else "gato"

col1, col2 = st.columns(2)
with col1:
    anios = st.number_input(
        "Años",
        min_value=0,
        max_value=30,
        value=2,
        step=1,
    )
with col2:
    meses = st.number_input(
        "Meses",
        min_value=0,
        max_value=11,
        value=0,
        step=1,
    )