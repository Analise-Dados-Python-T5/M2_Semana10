from pathlib import Path

import pandas as pd
from sqlalchemy import text

from conexao import engine  # o PostgreSQL do seu computador (veja conexao.py)

# O arquivo de dados, encontrado a partir da pasta deste script
DADOS = Path(__file__).resolve().parent.parent / "dados" / "pib_SC.parquet"

# As views dependem da tabela: apaga as views antes de recarregar
with engine.begin() as con:
    con.execute(text("DROP VIEW IF EXISTS vw_pib_ano"))
    con.execute(text("DROP VIEW IF EXISTS vw_pib_municipio"))

# Carga: a tabela com uma linha por município e ano
df = pd.read_parquet(DADOS)
df.to_sql("pib_sc", engine, if_exists="replace", index=False)

# Camada semântica: as métricas são definidas UMA vez, em views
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
    # Usada na prática do Power BI
    con.execute(text("""
        CREATE VIEW vw_pib_municipio AS
        SELECT ano, uf, municipio,
               municipio || ' (' || uf || ')'               AS municipio_uf,
               pib_mil_reais * 1000                         AS pib_reais,
               ROUND(pib_mil_reais * 1000 / pib_per_capita) AS populacao
        FROM pib_sc
    """))

print(len(df), "linhas carregadas e as views vw_pib_ano e vw_pib_municipio criadas")
