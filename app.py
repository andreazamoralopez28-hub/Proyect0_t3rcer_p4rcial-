import streamlit as st

from calculadora_edad import (
    calcular_edad_humana,
    obtener_etapa_vida,
)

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

tamano_key = "mediano"
if mascota_key == "perro":
    opcion_tamano = st.selectbox(
        "Tamaño del perro",
        options=["Pequeño (< 10 kg)", "Mediano (10 - 25 kg)", "Grande (> 25 kg)"],
        index=1,
    )
    mapa_tamano = {
        "Pequeño (< 10 kg)": "pequeno",
        "Mediano (10 - 25 kg)": "mediano",
        "Grande (> 25 kg)": "grande",
    }
    tamano_key = mapa_tamano[opcion_tamano]

if st.button("Calcular", type="primary"):
    edad_humana = calcular_edad_humana(
        mascota=mascota_key,
        anios=int(anios),
        meses=int(meses),
        tamano=tamano_key,
    )
    etapa = obtener_etapa_vida(edad_humana)

    st.divider()
    st.metric(label="Edad equivalente en años humanos", value=f"{edad_humana:.1f}")
    st.info(f"**Etapa aproximada:** {etapa}")
    st.caption(
        "Estimación orientativa sujeta a raza, genética, peso, alimentación y"
        " control veterinario."
    )
