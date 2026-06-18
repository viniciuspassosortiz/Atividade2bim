import streamlit as st
import pandas as pd

st.title("Dashboard de Vendas Simplificado")

dados = {
    "Produto": ["Teclado Mecânico", 
                "Mouse Wireless", 
                "Monitor Ultrawide", 
                "Cadeira Ergonômica"],
    "Quantidade Vendida": [45, 80, 15, 23],
    "Faturamento (R$)": [11250, 14400, 21750, 25300]
}

df = pd.DataFrame(dados)

# 1. Configuração dos Filtros na Barra Lateral
st.sidebar.header("Filtros do Sistema")

# Filtro de Threshold (Quantidade Mínima)
filtro_valores = [10, 20, 30]
select_filtro = st.sidebar.selectbox("Threshold Venda (Mínimo):", filtro_valores)

# Filtrando a tabela geral com base no número escolhido (10, 20 ou 30)
# Aqui ele só mantém os produtos cuja "Quantidade Vendida" é maior ou igual ao filtro
df_filtrado_por_qtd = df[df["Quantidade Vendida"] >= select_filtro]

# Filtro de Produto (atualizado dinamicamente com os produtos que restaram)
produto_selecionado = st.sidebar.selectbox("Escolha um produto para inspecionar:", df_filtrado_por_qtd["Produto"])

# 2. Métricas do Produto Selecionado
dados_produto = df_filtrado_por_qtd[df_filtrado_por_qtd["Produto"] == produto_selecionado]

# Um pequeno ajuste de segurança caso a lista fique vazia
if not dados_produto.empty:
    st.write(f"### Detalhes de: {produto_selecionado}")
    col1, col2 = st.columns(2)
    col1.metric("Qtd Vendida", int(dados_produto["Quantidade Vendida"].iloc[0]))
    col2.metric("Faturamento", f"R$ {dados_produto['Faturamento (R$)'].iloc[0]:,}")
else:
    st.warning("Nenhum produto atende aos critérios do filtro.")

# 3. Exibição da Tabela Geral Filtrada
st.write("### Tabela Geral de Produtos (Filtrada)")
st.dataframe(df_filtrado_por_qtd, use_container_width=True)

# 4. Gráfico de Faturamento Filtrado
st.write("### Gráfico de Faturamento por Produto")
st.bar_chart(data=df_filtrado_por_qtd, x="Produto", y="Faturamento (R$)")