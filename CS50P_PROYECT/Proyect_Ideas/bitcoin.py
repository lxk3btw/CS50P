import requests
import sys

if len(sys.argv) < 2:
    sys.exit("Missing command-line argument")

api = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")

try:
    n_bitcoin = float(sys.argv[1])
except ValueError:
    sys.exit("Missing command-line argument")

o = api.json()
bpi = o["bpi"]
usd = bpi["USD"]
bitcoin_value = usd["rate"].replace(",","")
result = float(bitcoin_value) * n_bitcoin
print(f"${result:,.4f}")
