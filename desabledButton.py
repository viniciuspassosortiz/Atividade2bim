import streamlit as st

st.title("Área Restrita da ETEC")

if "formulario_liberado" not in st.session_state:
    st.session_state.formulario_liberado = False

chave_professor = st.text_input("Insira a chave de liberação da prova:", type="password")

if st.button("Validar Chave"):
    if chave_professor == "etec123":
        st.session_state.formulario_liberado = True
        st.success("Chave correta! O campo abaixo foi liberado.")
    else:
        st.error("Chave incorreta. Tente novamente.")

st.divider()

input_liberado = not st.session_state.formulario_liberado

pergunta_prova = st.text_area(
    "Questão 1: Explique o que é um Banco de Dados:", 
    disabled=input_liberado,
    placeholder="Aguardando liberação do professor..."
)