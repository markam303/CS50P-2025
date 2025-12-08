### Bitcoin Price Index ###
import sys
import requests


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")
    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")
    
    API_key = "REMOVED"
    url = "https://rest.coincap.io/v3/assets/bitcoin?apiKey="
    response = requests.get(url + API_key)
    
    o = response.json()
    price = float(o["data"]["priceUsd"])

    amount = price * n
    
    print(f"${amount:,.4f}")
        
if __name__ == "__main__":
    main()