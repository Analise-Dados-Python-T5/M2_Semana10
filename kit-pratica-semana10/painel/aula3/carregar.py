import pandas as pd
from sqlalchemy import create_engine, text

# O nosso Data Warehouse: um PostgreSQL rodando num contêiner (Semana 8)
engine = create_engine("postgresql+psycopg://postgres:senha123@localhost:5432/postgres")

# A view depende da tabela: apaga a view antes de recarregar
with engine.begin() as con:
    con.execute(text("DROP VIEW IF EXISTS vw_pib_ano"))

# Carga: a tabela com uma linha por município e ano
df = pd.read_parquet("../dados/pib_SC.parquet")
df.to_sql("pib_sc", engine, if_exists="replace", index=False)

# Camada semântica simples: a métrica é definida UMA vez, numa view
with engine.begin() as con:
    con.execute(text("""
        CREATE VIEW vw_pib_ano AS
        SELECT ano,
               SUM(pib_mil_reais) / 1e6 AS pib_bi,
               SUM(pib_mil_reais) * 1000
                 / SUM(pib_mil_reais * 1000 / pib_per_capita) AS pib_per_capita
        FROM pib_sc
        GROUP BY ano
    """))

print(len(df), "linhas carregadas e a view vw_pib_ano criada")
