import requests
import sys


try:
    # get the argument
    if len(sys.argv) == 2:
        n = float(sys.argv[1])
    else:
        print("Missing command-line argument")
        sys.exit(1)
    #get the exchange rate
    response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    info = response.json()
    bitcoin_exchange = info["bpi"]["USD"]["rate_float"]
    amount = bitcoin_exchange * n
    print(f"${amount:,.4f}")


except ValueError:
    print("Argument must be number")
    sys.exit(1)

except requests.RequestException:
    sys.exit(1)
