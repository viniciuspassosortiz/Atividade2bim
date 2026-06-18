import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
import dashboard  # Importa o arquivo dashboard.py

# Configuração da página para aproveitar melhor o espaço da tela
st.set_page_config(layout="wide", page_title="Sistema de Chamados")

# Inicializa a variável de controle de navegação se ela não existir
if "page" not in st.session_state:
    st.session_state.page = "cadastro"

NOME_BANC = "banco_chamados_v5.db"

def renderizar_cadastro():
    # Garante a criação do banco de dados e da tabela com todas as colunas
    conn = sqlite3.connect(NOME_BANC)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tb_cliente (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            data TEXT,
            hora TEXT,
            servico TEXT,
            tecnico TEXT,
            observacao TEXT,
            status TEXT
        )
    ''')
    conn.close()

    LISTA_DEFEITOS = ["INTERNET", "SOFTWARE", "HARDWARE"]
    LISTA_TECNICOS = ["Tec.Felipe", "Tec.João", "Tec.Jorge"]
    LISTA_STATUS = ["Aberto", "Finalizado", "Atrasado"]

    st.title("💻 Sistema de Chamados")
    st.subheader("Abrir novo chamado:")

    # Layout de colunas para os dados principais
    col_cad_nome, col_data, col_hora, col_cad_servico, col_tecnico = st.columns(5)

    with col_cad_nome:
        cad_nome = st.text_input("Nome do Cliente:", key="cad_nome")
    with col_data:
        cad_data = st.date_input("Data:", value=datetime.now().date(), key="cad_data")
    with col_hora:
        cad_hora = st.time_input("Hora:", value=datetime.now().time(), key="cad_hora")
    with col_cad_servico:
        cad_servico = st.selectbox("Problema apresentado:", LISTA_DEFEITOS, key="cad_servico")
    with col_tecnico:
        cad_tecnico = st.selectbox("Técnico Responsável:", LISTA_TECNICOS, key="cad_tecnico")

    # Layout para Observação e Status
    col_obs, col_stat = st.columns([3, 1])
    with col_obs:
        cad_observacao = st.text_area("Observações do Chamado:", key="cad_observacao", placeholder="Escreva detalhes do problema aqui...")
    with col_stat:
        cad_status = st.selectbox("Status Inicial:", LISTA_STATUS, key="cad_status")

    # Botão de Envio
    if st.button("Salvar Cadastro", type="primary"):
        if cad_nome.strip():
            data_str = cad_data.strftime("%Y-%m-%d")
            hora_str = cad_hora.strftime("%H:%M:%S")
            
            conn = sqlite3.connect(NOME_BANC)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO tb_cliente (nome, data, hora, servico, tecnico, observacao, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (cad_nome.strip(), data_str, hora_str, cad_servico, cad_tecnico, cad_observacao.strip(), cad_status)
            )
            conn.commit()
            conn.close()
            st.success(f"Chamado do cliente '{cad_nome}' enviado com sucesso!")
            st.rerun()
        else:
            st.error("O campo 'Nome do Cliente' é obrigatório.")

    st.divider()

    st.subheader("📋 Gerenciamento e Edição de Chamados")

    # Carrega dados do banco para a Grid
    conn = sqlite3.connect(NOME_BANC)
    df_cliente = pd.read_sql_query("SELECT * FROM tb_cliente", conn)
    conn.close()

    # Tabela interativa para gerenciar dados
    dados_editados = st.data_editor(
        df_cliente, 
        width="stretch", 
        num_rows="dynamic",
        disabled=["id"],
        key="grid_cliente",
        column_config={
            "servico": st.column_config.SelectboxColumn("Problema", options=LISTA_DEFEITOS, required=True),
            "tecnico": st.column_config.SelectboxColumn("Técnico Responsável", options=LISTA_TECNICOS, required=True),
            "status": st.column_config.SelectboxColumn("Status", options=LISTA_STATUS, required=True),
            "observacao": st.column_config.TextColumn("Observações", width="large")
        }
    )

    # Botão para aplicar edições da Grid
    if st.button("Aplicar Alterações da Grid"):
        conn = sqlite3.connect(NOME_BANC)
        cursor = conn.cursor()
        ids_originais = set(df_cliente["id"])
        ids_finais = set(dados_editados["id"].dropna().astype(int))
        ids_deletados = ids_originais - ids_finais
        
        # Deleta registros removidos pelo usuário
        for id_del in ids_deletados:
            cursor.execute("DELETE FROM tb_cliente WHERE id = ?", (id_del,))
            
        # Atualiza registros modificados
        for index, linha in dados_editados.dropna(subset=["id"]).iterrows():
            id_atual = int(linha["id"])
            cursor.execute(
                "UPDATE tb_cliente SET nome = ?, data = ?, hora = ?, servico = ?, tecnico = ?, observacao = ?, status = ? WHERE id = ?",
                (linha["nome"], linha["data"], linha["hora"], linha["servico"], linha["tecnico"], linha["observacao"], linha["status"], id_atual)
            )
        conn.commit()
        conn.close()
        st.success("Alterações sincronizadas no banco com sucesso!")
        st.rerun()

    st.divider()

    # Seção de navegação para o dashboard
    st.subheader("Análise Estatística")
    if st.button("📊 Ir para o Dashboard de Gráficos", use_container_width=True):
        st.session_state.page = "dashboard"
        st.rerun()

# --- CONTROLADOR CENTRAL DE RENDERIZAÇÃO ---
if st.session_state.page == "dashboard":
    dashboard.renderizar()
else:
    renderizar_cadastro()