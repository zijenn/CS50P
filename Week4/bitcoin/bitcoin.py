import sys
import requests

if len(sys.argv) != 2:
    sys.exit("Missing argument")

try:
    number = float(sys.argv[1])

except ValueError:
    sys.exit("wrong")

response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=3bd97ff0efaa3cb6231da61515b10bb628b029eda360d4c9f8f2dd73cce8cac4")

o = response.json()
result = float(o["data"]["priceUsd"])
amount = number*result
print(f"${amount:,.4f}")
