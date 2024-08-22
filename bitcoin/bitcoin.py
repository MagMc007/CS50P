import requests
import sys


try:
    #get the argument
    if len(sys.argv)==2:
        n=float(sys.argv[1])
        
    response=requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    #get the exchange rate
    info=response.json()
    bitcoin_exchange=float(info["bpi"]["USD"]["rate"])*n


    print(f"${bitcoin_exchange:,.4f}")


except ValueError:
    print('Argument must be number')
    sys.exit()
except requests.RequestException:
    pass






