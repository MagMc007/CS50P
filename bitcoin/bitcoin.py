import requests
import sys


try:
    #get the argument
    if len(sys.argv)==2:
        n=float(sys.argv[1])
    response=requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    #get the exchange rate
    info=response.json()
    bitcoin_exchange=info["bpi"]["USD"]["rate"]
    print(bitcoin_exchange)


except ValueError:
    print('Argument must be number')
    sys.exit()
except requests.RequestException:
    pass






