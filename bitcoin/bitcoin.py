import requests
import sys

    #get the argument
try:
    if len(sys.argv)==2:
        n=float(sys.argv[1])
    else:
        print("Missing command-line argument")
        sys.exit()

    response=requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    info=response.json()
    bitcoin_exchange=info["bpi"]["USD"]["rate_float"]
    amount=bitcoin_exchange*n
    print(f"${amount:,.4f}")



except ValueError:
    print('Argument must be number')
    sys.exit()

except requests.RequestException:
    pass






