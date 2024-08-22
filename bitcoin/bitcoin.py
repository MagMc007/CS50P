import requests
import sys

    #get the argument
try:
    if len(sys.argv)==2:
        n=float(sys.argv[1])
    responese=requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    print(response)
except ValueError:
    print('Argument must be number')
    sys.exit()
except requests.RequestException:
    pass






