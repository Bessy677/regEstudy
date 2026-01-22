import streamlit as st
import pandas as pd
from datetime import time, date

st.title("Registro de Clases")

if "registro" not in st.session_state:
    st.session_state.registro = pd.DataFrame(columns=[
        "Nombre de la Clase",
        "Asignatura",
        "Nombre del Maestro",
        "Inicio de Clase",
        "Finalización de Clase",
        "Fecha de Registro"
    ])


DEFAULTS = {
    "nombre_clase": "",
    "asignatura": "Español",
    "maestro": "",
    "inicio": time(8, 0),
    "fin": time(9, 0),
    "fecha_registro": date.today()
}


if "reset_form" not in st.session_state:
    st.session_state.reset_form = False


if st.session_state.reset_form:
    for k, v in DEFAULTS.items():
        st.session_state[k] = v
    st.session_state.reset_form = False  


for k, v in DEFAULTS.items():
    st.session_state.setdefault(k, v)

asignaturas = ["Español", "Matemática", "Filosofía", "Estadística"]


asig_value = st.session_state.asignatura
asig_index = asignaturas.index(asig_value) if asig_value in asignaturas else 0

with st.form("form_clases"):
    nombre_clase = st.text_input("Nombre de la clase", key="nombre_clase")
    asignatura = st.selectbox("Asignatura", asignaturas, index=asig_index, key="asignatura")
    maestro = st.text_input("Nombre del maestro", key="maestro")

    col1, col2 = st.columns(2)
    with col1:
        inicio = st.time_input("Inicio de clase", key="inicio")
    with col2:
        fin = st.time_input("Finalización de clase", key="fin")

    fecha_registro = st.date_input("Fecha de registro de matrícula", key="fecha_registro")

    c1, c2, c3 = st.columns(3)
    with c1:
        agregar = st.form_submit_button("Agregar")
    with c2:
        limpiar_form = st.form_submit_button("Limpiar formulario")
    with c3:
        limpiar_registros = st.form_submit_button("Limpiar registros")


if agregar:
    nuevo_registro = {
        "Nombre de la Clase": st.session_state.nombre_clase,
        "Asignatura": st.session_state.asignatura,
        "Nombre del Maestro": st.session_state.maestro,
        "Inicio de Clase": st.session_state.inicio.strftime("%H:%M"),
        "Finalización de Clase": st.session_state.fin.strftime("%H:%M"),
        "Fecha de Registro": st.session_state.fecha_registro.strftime("%Y-%m-%d")
    }

    st.session_state.registro = pd.concat(
        [st.session_state.registro, pd.DataFrame([nuevo_registro])],
        ignore_index=True
    )
    st.success("Clase agregada correctamente")

 
if limpiar_form:
    st.session_state.reset_form = True
    st.info("Formulario limpiado")
    st.rerun()  


if limpiar_registros:
    st.session_state.registro = pd.DataFrame(columns=st.session_state.registro.columns)
    st.warning("Todos los registros han sido eliminados")


st.subheader("Clases Registradas")
st.dataframe(st.session_state.registro)


