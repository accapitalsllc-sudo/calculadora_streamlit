#voy a crear el script para una calculadora de cuota media

# stake_1 = float(input("introduce el stake del pick 1: "))
# cuota_1 = float(input("introduce la cuota del stake 1: "))

# stake_2 = float(input("introduce el stake del pick 2: "))
# cuota_2 = float(input("introduce la cuota del stake 2: "))

# def calculadora_cuotamedia():
#     a = stake_1 * cuota_1
#     b = stake_2 * cuota_2
#     c = stake_1 + stake_2
#     cuota_media = (a+b)/c
#     return cuota_media

# print(calculadora_cuotamedia())
    

import streamlit as st

st.set_page_config(page_title="Calculadora de Cuota Media", page_icon="📱", layout="centered")

st.title("Calculadora de Cuota Media")
st.caption("Introduce los stakes y cuotas de dos picks para obtener la cuota media.")

def parse_num(s: str) -> float:
    if s is None:
        raise ValueError("Valor vacío")
    s = s.strip().replace(",", ".")
    return float(s)

with st.form("form"):
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        stake1 = st.text_input("Stake 1", placeholder="p. ej. 10")
        stake2 = st.text_input("Stake 2", placeholder="p. ej. 15")
    with col2:
        cuota1 = st.text_input("Cuota 1", placeholder="p. ej. 1.80")
        cuota2 = st.text_input("Cuota 2", placeholder="p. ej. 2,10")

    calcular = st.form_submit_button("Calcular")

if calcular:
    try:
        s1 = parse_num(stake1)
        s2 = parse_num(stake2)
        q1 = parse_num(cuota1)
        q2 = parse_num(cuota2)

        if (s1 + s2) == 0:
            st.error("La suma de stakes no puede ser 0.")
        else:
            cuota_media = (s1 * q1 + s2 * q2) / (s1 + s2)
            st.success(f"✅ Cuota media: **{cuota_media:.2f}**")
    except Exception:
        st.error("⚠️ Revisa los valores: usa números (se acepta coma o punto).")

st.markdown("---")
st.caption("Consejo: en iPhone, comparte → **Añadir a pantalla de inicio** para usarla como app.")

