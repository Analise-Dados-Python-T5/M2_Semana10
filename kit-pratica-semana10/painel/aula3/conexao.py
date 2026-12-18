# Conexão com o PostgreSQL instalado no SEU computador (o do Módulo 1).
# Troque SUA_SENHA pela senha do usuário postgres que você criou na instalação.
# Este arquivo guarda a sua senha: não envie para o GitHub.
from sqlalchemy import URL, create_engine

USUARIO = "postgres"
SENHA = "SUA_SENHA"
HOST = "localhost"   # o banco está no próprio computador
PORTA = 5432         # porta padrão do PostgreSQL
BANCO = "dw_pib"     # crie antes no pgAdmin: Databases > Create > Database

# URL.create monta o endereço sem quebrar com senhas que têm @, : ou /
url = URL.create("postgresql+psycopg", username=USUARIO, password=SENHA,
                 host=HOST, port=PORTA, database=BANCO)
engine = create_engine(url)
