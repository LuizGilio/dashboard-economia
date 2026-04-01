# Dashboard de Inflação — IPCA

Dashboard interativo que consome dados reais do Banco Central do Brasil e visualiza a inflação (IPCA) de 2020 a 2024.

## Tecnologias

- Python 3.12
- Pandas
- Streamlit
- Plotly
- Requests

## Funcionalidades

- Variação mensal do IPCA com gráfico de barras colorido
- Inflação acumulada no ano com gráfico de linha
- Comparativo anual de 2020 a 2024
- Filtro interativo por ano
- Tabela com dados brutos
- Dados em tempo real via API do Banco Central

## Como rodar

Clone o repositório:
```bash
git clone https://github.com/LuizGilio/dashboard-economia.git
```

Entre na pasta:
```bash
cd dashboard-economia
```

Crie e ative o ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate
```

Instale as dependências:
```bash
pip install -r requirements.txt
```

Rode o dashboard:
```bash
streamlit run dashboard.py
```

Acesse no navegador:
```
http://localhost:8501
```

## Fonte dos dados

Banco Central do Brasil — Sistema Gerenciador de Séries Temporais (SGS)
Série 433 — IPCA variação mensal

## Aprendizados

- Consumo de APIs públicas com Requests
- Manipulação de dados com Pandas
- Criação de dashboards com Streamlit
- Gráficos interativos com Plotly
- Cálculo de inflação acumulada