# Kit das práticas da Semana 10 (Dashboards)

As práticas em Streamlit rodam no GitHub Codespaces, dentro da cota gratuita da conta pessoal do GitHub.
As práticas em Power BI rodam no seu Windows, com o Power BI Desktop (gratuito, pela Microsoft Store)
e o PostgreSQL e o pgAdmin instalados no Módulo 1. Nada disso precisa de cartão.

Para o Streamlit, arraste a pasta `painel` deste kit para o painel de arquivos do Codespace.
Para o Power BI, descompacte o kit numa pasta do seu computador.

## Aula 2: o primeiro painel (lendo o arquivo do pipeline)

```bash
cd painel
pip install -r requirements.txt
cd aula2
streamlit run painel.py
```

Quando o Codespace avisar da porta 8501, clique em **Open in Browser**.
Resultado esperado em 2021: PIB total de R$ 428,6 bi, 22,7% sobre 2020, 295 municípios, maior PIB em Itajaí.
Para desligar: Ctrl + C.

## Aula 2: o mesmo painel no Power BI Desktop

1. Instale o Power BI Desktop pela Microsoft Store. Em Arquivo > Opções e configurações > Opções,
   desmarque Data/hora automática em GLOBAL > Carregamento de dados e em ARQUIVO ATUAL > Carregamento de dados.
2. Obter dados > Texto/CSV > `painel/dados/pib_municipios.csv` > Transformar dados.
3. Apague a etapa Tipo Alterado. Em `pib_mil_reais` e `pib_per_capita`: Alterar tipo > Usando localidade >
   Número decimal com Inglês (Estados Unidos). Confira: Alta Floresta D'Oeste, 2010, PIB de 262.076,878.
4. Siga os passos dos slides (colunas no Power Query, medidas em DAX e o painel).

Resultado esperado em 2021: Brasil R$ 9,01 tri, R$ 42.248 por pessoa, 18,4% sobre 2020, 5.570 municípios.
SC: R$ 428,6 bi, R$ 58.401 por pessoa e 22,7%, os mesmos números do painel em Streamlit.

## Aula 3: o painel ligado ao Data Warehouse (PostgreSQL)

```bash
docker run -d --name dw -p 5432:5432 -e POSTGRES_PASSWORD=senha123 postgres:16
cd ../aula3
python carregar.py          # 3534 linhas carregadas e a view vw_pib_ano criada
streamlit run painel_dw.py
```

Se `carregar.py` der erro de conexão, espere alguns segundos (o banco ainda está ligando) e rode de novo.
A senha `senha123` é só para a aula: nunca use uma senha assim de verdade.

### Desafio da camada semântica

1. Em `carregar.py`, no fim do SELECT da view, acrescente `COUNT(*) AS municipios`
   (não esqueça a vírgula no fim da linha de cima).
2. Rode `python carregar.py` de novo.
3. Em `painel_dw.py`, troque `st.columns(2)` por `st.columns(3)` e acrescente
   `c3.metric("Municípios", int(linha.municipios))`.
4. Resultado esperado em 2021: 295 municípios.

## Aula 3: o Power BI ligado ao PostgreSQL do Módulo 1

1. No pgAdmin, crie o banco `dw_pib` (Databases > Create > Database).
2. Selecione `dw_pib` > Tools > Query Tool > abra `powerbi/dw_pib.sql` > Execute (F5).
   O script cria a tabela `pib_sc` (3534 linhas) e as views `vw_pib_ano` e `vw_pib_municipio`.
   Pode rodar de novo: ele apaga e recria tudo.
3. No Power BI: Obter dados > Banco de dados PostgreSQL. Servidor `localhost`, banco `dw_pib`.
   Faça um arquivo em modo Importar (`pib_importar.pbix`) e outro em DirectQuery (`pib_directquery.pbix`).
   Credenciais: aba Banco de dados, usuário `postgres` e a senha do Módulo 1.
   Se aparecer o aviso de criptografia, clique em OK (a conexão é local).

Resultado esperado em 2021: R$ 428,6 bi. No teste do UPDATE, R$ 476,3 bi; não esqueça de desfazer.

## Para desligar

Ctrl + C no Streamlit, `docker rm -f dw` para apagar o banco e pare o Codespace
(menu Codespaces, Stop current codespace).
Guarde os arquivos .pbix: eles voltam na Semana 11. O banco `dw_pib` do computador pode ficar.
