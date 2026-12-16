import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

st.set_page_config(page_title="PIB de SC", layout="wide")
st.title("PIB de Santa Catarina: painel da secretaria")

def br(valor, casas=1):  # 1234.5 -> "1.234,5"
    return f"{valor:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")

# Conexão: tipo de banco, usuário, senha, host, porta e banco
URL = "postgresql+psycopg://postgres:senha123@localhost:5432/postgres"
engine = create_engine(URL)

# Os KPIs vêm da view (camada semântica): ninguém recalcula do seu jeito
anos = pd.read_sql("SELECT * FROM vw_pib_ano ORDER BY ano", engine)
ano = st.sidebar.selectbox("Ano", anos["ano"][::-1])
linha = anos[anos["ano"] == ano].iloc[0]
ant = anos[anos["ano"] == ano - 1]

c1, c2 = st.columns(2)
delta = f"{br((linha.pib_bi / ant.pib_bi.iloc[0] - 1) * 100)}%" if len(ant) else None
c1.metric("PIB total", f"R$ {br(linha.pib_bi)} bi", delta)
c2.metric("PIB per capita", f"R$ {br(linha.pib_per_capita, 0)}")

st.subheader("Evolução do PIB de SC (R$ bilhões)")
st.line_chart(anos.astype({"ano": str}).set_index("ano")["pib_bi"])

# Detalhe por município: consulta direta à tabela
municipios = st.sidebar.multiselect("Municípios", ["Itajaí", "Joinville", "Florianópolis", "Blumenau", "Chapecó"],
                                    default=["Itajaí", "Florianópolis"])
if municipios:
    sql = ("SELECT ano, municipio, pib_mil_reais / 1e6 AS pib_bi "
           "FROM pib_sc WHERE municipio = ANY(%(m)s)")
    det = pd.read_sql(sql, engine, params={"m": municipios})
    st.subheader("Comparar municípios (R$ bilhões)")
    st.line_chart(det.astype({"ano": str}).pivot(index="ano", columns="municipio", values="pib_bi"))
