import requests
import sys

try:
    request = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json").json()
    usdData = request["bpi"]["USD"]
    usdRate = float(usdData['rate_float'])

    if len(sys.argv) == 2:
        number = float(sys.argv[1])
        rate = usdRate * number
        print(f"${rate:,.4f}")
    else:
        sys.exit("Command-line argument is not a number")
except requests.RequestException:
    sys.exit(0)
except ValueError:
    sys.exit("Command-line argument is not a number")

