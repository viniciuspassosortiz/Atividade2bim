import streamlit as st

st.set_page_config(
    page_title="App ETEC Urupês", 
    layout="wide"
)

st.title("Primeiro App com Streamlit")

st.subheader("Bem-vindo ao curso de Desenvolvimento de Sistemas de :blue[Urupês]")

nome_aluno = st.text_input("Digite o seu nome:")

if st.button("Confirmar"):
    if nome_aluno.strip():
        st.success(f"Olá, {nome_aluno}! Seu primeiro app web está funcionando.")
    else:
        st.error("Por favor, digite um nome válido.")    