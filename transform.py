from extract import price_btc_usd

def calculate_progress():
    btc_usd, btc_rub, usd_rub = price_btc_usd()
    ford_mustang_cost_usd = 10500
    my_btc = 90000 / btc_rub
    my_usdt = round(my_btc * btc_usd, 2)
    percent_progress_mustang = round((my_usdt / ford_mustang_cost_usd) * 100, 2)

    return my_usdt, my_btc, usd_rub, percent_progress_mustang
