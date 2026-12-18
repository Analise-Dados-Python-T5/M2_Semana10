# Kit das práticas da Semana 10 (Dashboards)

A prática em Streamlit da Aula 2 roda no GitHub Codespaces, dentro da cota gratuita da conta pessoal do GitHub.
A prática em Streamlit da Aula 3 e as práticas em Power BI rodam no seu Windows, com o PostgreSQL e o pgAdmin
instalados no Módulo 1, o Python, o VS Code e o Power BI Desktop (gratuito, pela Microsoft Store).
Nada disso precisa de cartão.

Para a Aula 2, arraste a pasta `painel` deste kit para o painel de arquivos do Codespace.
Para a Aula 3 e o Power BI, descompacte o kit numa pasta do seu computador.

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

## Aula 3: o painel ligado ao Data Warehouse (PostgreSQL do seu computador)

Esta parte roda no seu Windows, e não no Codespace: o banco é o PostgreSQL instalado no Módulo 1.
Precisa do Python no computador (python.org ou Microsoft Store) e do VS Code.

1. No pgAdmin, crie o banco `dw_pib` (Databases > Create > Database).
2. Abra `painel/aula3/conexao.py` e troque `SUA_SENHA` pela senha do usuário `postgres` do Módulo 1.
   Esse arquivo guarda a sua senha: não envie para o GitHub.
3. No VS Code, abra a pasta do kit e um terminal (Terminal > New Terminal):

```powershell
cd painel
python -m pip install -r requirements.txt
cd aula3
python carregar.py                  # 3534 linhas carregadas e as views vw_pib_ano e vw_pib_municipio criadas
python -m streamlit run painel_dw.py
```

Na primeira vez, o Streamlit pode pedir um e-mail no terminal: aperte Enter para pular.
O painel abre no navegador, em `localhost:8501`. Resultado esperado em 2021: R$ 428,6 bi, 22,7% e R$ 58.401.

Se aparecer `password authentication failed`, a senha em `conexao.py` está errada.
Se aparecer `database "dw_pib" does not exist`, falta criar o banco no pgAdmin (passo 1).
Se aparecer `connection refused`, o serviço do PostgreSQL está parado (Serviços do Windows > postgresql > Iniciar).

### Desafio da camada semântica

1. Em `carregar.py`, no fim do SELECT da view, acrescente `COUNT(*) AS municipios`
   (não esqueça a vírgula no fim da linha de cima).
2. Rode `python carregar.py` de novo.
3. Em `painel_dw.py`, troque `st.columns(2)` por `st.columns(3)` e acrescente
   `c3.metric("Municípios", int(linha.municipios))`.
4. Resultado esperado em 2021: 295 municípios.

## Aula 3: o Power BI ligado ao PostgreSQL do Módulo 1

1. O banco `dw_pib` é o mesmo da prática em Streamlit: o `carregar.py` já criou a tabela `pib_sc`
   (3534 linhas) e as views `vw_pib_ano` e `vw_pib_municipio`.
2. Quem não fez a parte do Streamlit: crie o banco `dw_pib` no pgAdmin, selecione `dw_pib` > Tools >
   Query Tool > abra `powerbi/dw_pib.sql` > Execute (F5). O resultado é o mesmo, e pode rodar de novo.
3. No Power BI: Obter dados > Banco de dados PostgreSQL. Servidor `localhost`, banco `dw_pib`.
   Faça um arquivo em modo Importar (`pib_importar.pbix`) e outro em DirectQuery (`pib_directquery.pbix`).
   Credenciais: aba Banco de dados, usuário `postgres` e a senha do Módulo 1.
   Se aparecer o aviso de criptografia, clique em OK (a conexão é local).

Resultado esperado em 2021: R$ 428,6 bi. No teste do UPDATE, R$ 476,3 bi; não esqueça de desfazer.

## Para desligar

Para parar um painel do Streamlit, aperte Ctrl + C no terminal.
Na Aula 2, pare o Codespace no fim (menu Codespaces, Stop current codespace).
Guarde os arquivos .pbix: eles voltam na Semana 11. O banco `dw_pib` do computador pode ficar.
