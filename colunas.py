import streamlit as st

st.set_page_config(layout="wide")
st.title("Painel de Desempenho Acadêmico")
st.subheader("Curso de Desenvolvimento de Sistemas - Etec Elias Nechar")

st.info("Os dados abaixo Serão atualizados em tempo real diretamente do banco de dados da escola.")
st.divider()
st.markdown("### Métricas Gerais do Período")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total de Alunos Matriculados",
              value="142",
              delta= "-1 alunos")
    st.caption("Aumento de 6% em relação ao semestre anterior.")

with col2:
    st.metric(label="Média Geral das Turmas",
              value="7.8 / 10",
              delta="0.2",
              delta_color="normal")
    st.caption("Meta institucional estabelecida: 7.0")

with col3:
    st.metric(label="taxa de Evasão (desistência)", value="2.4%", delta="-2.9", delta_color="inverse")
    st.caption("Queda expressiva devido às aulas de Logica de Programação!")        
