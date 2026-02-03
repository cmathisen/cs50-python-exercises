import sys
import requests

def main():
    if len(sys.argv) != 2:
        sys.exit('Missing command-line argument')
    btc_amount = get_btc_amount()
    btc_obj = make_request().json()
    btc_price = btc_obj['data']['priceUsd']
    final_cost = btc_amount * float(btc_price)
    print(f"${final_cost:,.04f}")

def get_btc_amount():
    try:
        return float(sys.argv[1])
    except ValueError:
        sys.exit('Command-line argument is not a number')

def make_request():
    endpoint = get_endpoint()
    api_key = get_api_key()
    try:
        return requests.get(f"https://{endpoint}/bitcoin?apiKey={api_key}")
    except requests.RequestException:
        sys.exit('There was a problem with the request')

def get_endpoint():
    return 'rest.coincap.io/v3/assets'

def get_api_key():
    return '9b03afcb2abdc35970b4af6c30cb990748d7e569bd9967e7bf878c372805aba8'

if __name__ == '__main__':
    main()
