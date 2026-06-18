import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(layout="wide")

st.title("CRUD com ComboBox na Grid") 
st.caption("Etec Elias Nechar — Seleção na Grid")

NOME_BANCO = "crud_grid.db"

conn = sqlite3.connect(NOME_BANCO)
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS tb_alunos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        curso TEXT
    )
''')

LISTA_CURSOS = ["Desenvolvimento de Sistemas",
                 "Administração", 
                 "Edificações"]

st.subheader("Cadastrar Novo Aluno")
col_cad_nome, col_cad_curso = st.columns(2)

with col_cad_nome:
    cad_nome = st.text_input("Nome do Novo Aluno:",
                              key="cad_nome")
with col_cad_curso:
    cad_curso = st.selectbox("Curso:", LISTA_CURSOS, 
                             key="cad_curso")

if st.button("Salvar Cadastro"):
    if cad_nome.strip():
        conn = sqlite3.connect(NOME_BANCO)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tb_alunos (nome, curso) VALUES (?, ?)",
                        (cad_nome.strip(), cad_curso))
        conn.commit()
        conn.close()
        st.success(f"Aluno '{cad_nome}' cadastrado!")
        st.rerun()
    else:
        st.error("O campo nome é obrigatório.")

st.divider()

st.subheader("Gerenciamento de Alunos")

conn = sqlite3.connect(NOME_BANCO)
df_alunos = pd.read_sql_query("SELECT * FROM tb_alunos", conn)
conn.close()

dados_editados = st.data_editor(
    df_alunos, 
    width="stretch", 
    num_rows="dynamic",
    disabled=["id"],
    key="grid_alunos",
    column_config={
        "curso": st.column_config.SelectboxColumn(
            "Curso do Aluno",         
            help="Selecione o curso da lista",
            width="medium",
            options=LISTA_CURSOS,     
            required=True           
        )
    }
)

if st.button("Aplicar Alterações da Grid", type="primary"):
    conn = sqlite3.connect(NOME_BANCO)
    cursor = conn.cursor()
    
    ids_originais = set(df_alunos["id"])
    ids_finais = set(dados_editados["id"].dropna().astype(int))
    ids_deletados = ids_originais - ids_finais
    
    for id_del in ids_deletados:
        cursor.execute("DELETE FROM tb_alunos WHERE id = ?", (id_del,))
        
    for index, linha in dados_editados.dropna(subset=["id"]).iterrows():
        id_atual = int(linha["id"])
        nome_atual = linha["nome"]
        curso_atual = linha["curso"]
        
        cursor.execute("UPDATE tb_alunos SET nome = ?, curso = ? WHERE id = ?",
                        (nome_atual, curso_atual, id_atual))
        
    conn.commit()
    conn.close()
    
    st.success("Alterações gravadas com sucesso com validação de opções!")
    st.rerun()