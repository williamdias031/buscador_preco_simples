import requests
from bs4 import BeautifulSoup
import re

"""
Rastreador de Preços Simples
Autor: William Dias 
Busca o preço de um produto em site estático como Mercado Livre ou algum produto de teste (onde o preço esteja no HTML direto)
for menor ou igual ao preço desejado.
"""
URL_PRODUTO = "https://www.mercadolivre.com.br/placa-mae-gigabyte-b550m-aorus-elite-rev-13-amd-am4-matx-ddr4-cor-preto/p/MLB22651456#polycard_client=search-nordic&searchVariation=MLB22651456&wid=MLB5373077012&position=2&search_layout=grid&type=product&tracking_id=ef08367f-a217-4f4c-92da-cd021ac2b062&sid=search"
PRECO_DESEJADO = 2000.00

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
}

try:
    resposta = requests.get(URL_PRODUTO, headers=HEADERS)
    resposta.raise_for_status()

    sopa = BeautifulSoup(resposta.text, "html.parser")

    # Tenta achar o preço por classe conhecida
    preco_elemento = sopa.find("span", class_="andes-money-amount__fraction")

    # Se não encontrar, tenta buscar por regex (número com R$)
    if not preco_elemento:
        match = re.search(r'R\$ ?\d{1,3}(\.\d{3})*(,\d{2})?', resposta.text)
        if match:
            preco_texto = match.group()
            preco_texto = preco_texto.replace("R$", "").replace(".", "").replace(",", ".").strip()
            preco_atual = float(preco_texto)
        else:
            preco_atual = None
    else:
        preco_texto = preco_elemento.get_text().strip()
        preco_texto = preco_texto.replace(".", "")
        preco_atual = float(preco_texto)

    if preco_atual:
        print(f"💰 Preço atual: R${preco_atual:.2f}")
        if preco_atual <= PRECO_DESEJADO:
            print("✅ Está abaixo do preço desejado! Hora de comprar!")
        else:
            print("⏳ Ainda está acima do preço desejado.")
    else:
        print("⚠️ Não foi possível encontrar o preço.")

except requests.RequestException as e:
    print(f"Erro na requisição: {e}")
