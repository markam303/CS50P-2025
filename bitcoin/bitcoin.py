### Bitcoin Price Index ###
import sys
import requests


def main():
    if (sys.argv) != 2:
        sys.exit("Usage: bitcoin.py <float>")
    
    API_key = "REMOVED"
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=" + API_key)
        
if __name__ == "__main__":
    main()