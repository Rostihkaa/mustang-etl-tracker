import requests
def price_btc_usd():
    domain = "https://" + "api." + "coingecko.com"
    path = "/api/v3/simple/price?ids=bitcoin,tether&vs_currencies=usd,rub"
    url = domain + path


# Отправляем GET-запрос к серверу
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        usd_rub = data['tether']['rub']
        btc_usd = data["bitcoin"]['usd']
        btc_rub = data['bitcoin']['rub']
        return btc_usd, btc_rub, usd_rub