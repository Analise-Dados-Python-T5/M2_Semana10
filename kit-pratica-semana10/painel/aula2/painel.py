import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="PIB de SC", layout="wide")
st.title("PIB dos municípios de Santa Catarina")

# Extração direta: lê o arquivo que o pipeline (Semana 9) gravou
df = pd.read_parquet("../dados/pib_SC.parquet")

ano = st.selectbox("Ano", sorted(df["ano"].unique(), reverse=True))
atual = df[df["ano"] == ano]
anterior = df[df["ano"] == ano - 1]

def br(valor, casas=1):  # 1234.5 -> "1.234,5"
    return f"{valor:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")

# KPIs
pib = atual["pib_mil_reais"].sum() / 1e6                  # em R$ bilhões
pib_ant = anterior["pib_mil_reais"].sum() / 1e6
variacao = (pib / pib_ant - 1) * 100 if pib_ant else None

c1, c2, c3 = st.columns(3)
c1.metric("PIB total", f"R$ {br(pib)} bi",
          f"{br(variacao)}% sobre {ano - 1}" if variacao is not None else None)
c2.metric("Municípios", len(atual))
c3.metric("Maior PIB", atual.loc[atual["pib_mil_reais"].idxmax(), "municipio"])

# Gráfico: os 10 maiores PIBs do ano
top10 = atual.nlargest(10, "pib_mil_reais").assign(pib_bi=lambda d: d["pib_mil_reais"] / 1e6)
fig = px.bar(top10, x="pib_bi", y="municipio", orientation="h",
             labels={"pib_bi": "R$ bilhões", "municipio": ""})
fig.update_yaxes(categoryorder="total ascending")         # maior no topo
st.subheader(f"Os 10 maiores PIBs em {ano}")
st.plotly_chart(fig)
