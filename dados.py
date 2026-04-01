import requests
import pandas as pd

def buscar_ipca():
    url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json&dataInicial=01/01/2020&dataFinal=31/12/2024"
    
    resposta = requests.get(url)
    dados_brutos = resposta.json()
    
    registros = []
    for item in dados_brutos:
        registros.append({
            "data_str": item["data"],
            "ipca": float(item["valor"])
        })
    
    df = pd.DataFrame(registros)
    
    df["data"] = pd.to_datetime(df["data_str"], format="%d/%m/%Y")
    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month
    df = df.sort_values("data").reset_index(drop=True)
    
    return df

def calcular_acumulado_ano(df):
    def acumulado(grupo):
        fator = 1.0
        acumulados = []
        for valor in grupo["ipca"]:
            fator = fator * (1 + valor / 100)
            acumulados.append(round((fator - 1) * 100, 2))
        grupo = grupo.copy()
        grupo["acumulado"] = acumulados
        return grupo
    
    df["ano"] = df["data"].dt.year
    resultado = df.groupby("ano", group_keys=False).apply(acumulado)
    resultado["ano"] = resultado["data"].dt.year
    return resultado