import streamlit as st

st.title("Sistema de Notas da ETEC")

st.write("Insira as notas do aluno para calcular a média final:")

nota1 = st.number_input("Nota do 1º Bimestre:", min_value=0.0, max_value=10.0, value=6.0, step=0.5)
nota2 = st.number_input("Nota do 2º Bimestre:", min_value=0.0, max_value=10.0, value=5.0, step=0.5)

media = (nota1 + nota2) / 2

st.markdown(f"### A média final é: **{media:.1f}**")

if media >= 6.0:

  st.success("Aluno Aprovado!")

elif media >= 4.0:

 st.warning("Aluno em Recuperação.") 

else:

 st.error("Aluno Reprovado.")