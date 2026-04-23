import requests

def get_crypto_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

    try:
        response = requests.get(url)
        data = response.json()

        print("API response:",data)

        if "bitcoin" in data and "usd" in data["bitcoin"]:
            return {
                "crypto": "BTC",
                "price": data["bitcoin"]["usd"]
            }
        else:
            #fall back if Api fails
            return {
                "crypto":"BTC",
                "price":None
            }
    except Exception as e:
        print("API Error:", e)
        return {
            "crypto": "BTC",
            "price": None
        }
        
    