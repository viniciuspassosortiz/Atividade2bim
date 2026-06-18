import streamlit as st

st.title("Formulario de Cadastro")
aceitou_termos = st.checkbox("Aceito os termos e condições do sistema")
bloquear_campo = not aceitou_termos

nome_completo = st.text_input(
    "Digite seu nome completo:",
    disabled=bloquear_campo,
    placeholder="Preencha os termos acima primeiro..."
)

if st.button("Enviar Cadastro", disabled=bloquear_campo):
    st.success("Cadastro enviado com sucesso!")