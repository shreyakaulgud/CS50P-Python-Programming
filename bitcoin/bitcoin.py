import sys
import requests

API_KEY = "e6c5ad37e13d2e3ee6a482c55677a98d579d401965a93b412f58d4016b380737"

def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        price = float(data["data"]["priceUsd"])

        total_cost = n * price

        print(f"${total_cost:,.4f}")

    except requests.RequestException:
        sys.exit("Error fetching Bitcoin price")


if __name__ == "__main__":
    main()
