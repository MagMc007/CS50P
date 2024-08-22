import requests
import sys


try:
    #get the argument
    if len(sys.argv)==2:
        n=float(sys.argv[1])
    else:
        print('Missing command-line argument')
        sys.exit()

    response=requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    #get the exchange rate
    info=response.json()
    bitcoin_exchange=float(info["bpi"]["USD"]["rate"])


    #print(f"${bitcoin_exchange:,.4f}")


except ValueError:
    print('Command-line argument is not a number')
    sys.exit()

except requests.RequestException:
    pass






