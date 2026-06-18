import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

NOME_BANC = "banco_chamados_v5.db"

def renderizar():
    st.title("📊 Dashboard Analítico de Chamados")

    # Botão de retorno seguro alterando o estado global
    if st.button("⬅️ Voltar para Tela de Cadastro", type="secondary"):
        st.session_state.page = "cadastro"
        st.rerun()

    st.divider()

    # Coleta de dados
    conn = sqlite3.connect(NOME_BANC)
    df = pd.read_sql_query("SELECT * FROM tb_cliente", conn)
    conn.close()

    if df.empty:
        st.info("Nenhum chamado encontrado no banco de dados. Cadastre alguns itens na tela inicial para visualizar os gráficos!")
    else:
        # Configuração dos filtros laterais (Sidebar)
        st.sidebar.header("⚙️ Painel de Filtros")
        
        status_selecionado = st.sidebar.selectbox(
            "Filtrar por Status do Chamado:",
            ["Todos", "Aberto", "Finalizados", "Atrasados"],
            key="filtro_status_dashboard"
        )
        
        tecnicos_disponiveis = ["Todos"] + list(df["tecnico"].unique())
        tecnico_selecionado = st.sidebar.selectbox(
            "Filtrar por Técnico:", 
            tecnicos_disponiveis, 
            key="filtro_tecnico_dashboard"
        )
        
        # Criação de cópia do DataFrame para aplicar os filtros selecionados
        df_filtrado = df.copy()
        
        if tecnico_selecionado != "Todos":
            df_filtrado = df_filtrado[df_filtrado["tecnico"] == tecnico_selecionado]
            
        if status_selecionado == "Aberto":
            df_filtrado = df_filtrado[df_filtrado["status"] == "Aberto"]
        elif status_selecionado == "Finalizados":
            df_filtrado = df_filtrado[df_filtrado["status"] == "Finalizado"]
        elif status_selecionado == "Atrasados":
            df_filtrado = df_filtrado[df_filtrado["status"] == "Atrasado"]

        # Seção de cartões de métricas (KPIS)
        st.subheader(f"Métricas Atuais — Visão: {status_selecionado}")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Chamados na Visão Atual", len(df_filtrado))
        with col2:
            st.metric("Total Finalizados (Banco)", len(df[df["status"] == "Finalizado"]))
        with col3:
            st.metric("Total Atrasados (Banco)", len(df[df["status"] == "Atrasado"]))

        st.divider()

        st.subheader("Gráficos de Desempenho")

        # Impede que os gráficos quebrem se o filtro resultar em tabela vazia
        if not df_filtrado.empty:
            # Gráfico de barras: Cruzando Nome do Técnico com o Tipo de Problema
            fig_barras = px.histogram(
                df_filtrado, 
                x="tecnico", 
                color="servico",
                barmode="group",
                title="Relação de Problemas alocados por Técnico",
                labels={"tecnico": "Técnico Responsável", "count": "Quantidade de Chamados", "servico": "Problema Relatado"},
                color_discrete_sequence=px.colors.qualitative.Set2
            )
            st.plotly_chart(fig_barras, use_container_width=True)

            # Gráficos em formato de setores (Pizza) divididos em duas colunas
            col_graf_1, col_graf_2 = st.columns(2)
            with col_graf_1:
                fig_pizza_problema = px.pie(
                    df_filtrado, names="servico", title="Proporção dos Tipos de Problemas",
                    hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel
                )
                st.plotly_chart(fig_pizza_problema, use_container_width=True)
                
            with col_graf_2:
                fig_pizza_tecnico = px.pie(
                    df_filtrado, names="tecnico", title="Participação por Técnico Responsável",
                    hole=0.4, color_discrete_sequence=px.colors.qualitative.Safe
                )
                st.plotly_chart(fig_pizza_tecnico, use_container_width=True)
        else:
            st.warning(f"Atenção: Não existem chamados registrados com o status '{status_selecionado}' para os filtros escolhidos.")