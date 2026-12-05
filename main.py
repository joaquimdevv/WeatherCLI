import requests ##biblioteca externa
from rich.console import Console
from rich.panel import Panel


url = "https://geocoding-api.open-meteo.com/v1/search"

def buscar_cidade(nome):

    parametros = {
    "name": nome,
    "count": 5,
    "language": "pt",
    "format": "json"
    }

    try:
        resposta = requests.get(url, params=parametros, timeout=10)

    except requests.exceptions.ConnectionError:
        print("Sem conexão com a internet.")
        return None

    except requests.exceptions.Timeout:
        print("A requisição demorou demais.")
        return None
    dados = resposta.json()


    if resposta.status_code == 200:
        lista_dados = (dados["results"])

        if not lista_dados:
            print("Não há dados a serem consultados.")
            return None
        else:
            nome = lista_dados[0]["name"]
            latitude = lista_dados[0]["latitude"]
            longitude = lista_dados[0]["longitude"]

            return nome, latitude, longitude
    else:
        print("Falha na requisição da API")
        return None

#Desempacotamento de Tuplas

resultado = buscar_cidade("Pescaria Brava")

if resultado is not None:

    nome, latitude, longitude = resultado #nome, latitude e longitude viraram 3 variáveis distintas. Resultado continua como Tupla

else:
    print("Não há cidades.")

#API METEOROLÓGICA

import requests


def buscar_clima(latitude, longitude):
    url_clima = "https://api.open-meteo.com/v1/forecast"

    parametros_clima = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,relative_humidity_2m,apparent_temperature,is_day"
        ),
        "timezone": "auto",
    }

    resposta_clima = requests.get(url_clima, params=parametros_clima)

    if resposta_clima.status_code == 200:
        dados_meteorologicos = resposta_clima.json()
        dados_atuais = dados_meteorologicos["current"]

        umidade_relativa=dados_atuais['relative_humidity_2m']
        sensacao_termica=dados_atuais['apparent_temperature']
        dia_noite=dados_atuais['is_day']
        temperatura = dados_atuais["temperature_2m"]

        if dia_noite == 1:
            periodo = "Dia"
        else:
            periodo = "Noite"

        return umidade_relativa, sensacao_termica, periodo, temperatura
        
    else:
        print(f"Erro na requisição: {resposta_clima.status_code}")

resultado_clima = buscar_clima(latitude, longitude)

umidade_relativa, sensacao_termica, periodo, temperatura = resultado_clima

console = Console()

painel = Panel(
    "[bold cyan]WEATHER CLI[/bold cyan]\n\n"
    "Cidade: Pescaria Brava\n"
    "Temperatura: 24.5°C\n"
    "Sensação térmica: 26.1°C\n"
    "Umidade: 78%",
    title="Informações meteorológicas",
    border_style="cyan"
)

console.print(painel)