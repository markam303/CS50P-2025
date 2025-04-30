### Bitcoin Price Index ###
import sys
import requests
import json


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: bitcoin.py <float>")
    
    API_key = "REMOVED"
    url = "https://rest.coincap.io/v3/assets/bitcoin?apiKey="
    response = requests.get(url + API_key)
    
    o = response.json()
    price = float(o["data"]["priceUsd"])
    n = float(sys.argv[1])
    amount = price * n
    
    print(price)
    print(f"${amount:,.4f}")
        
if __name__ == "__main__":
    main()