import requests

def convert_currency(amount, from_currency, to_currency):
    api_key = "88de2dad488f783b66b9b8b3"  # Your actual key
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_currency}/{to_currency}/{amount}"
    response = requests.get(url)
    data = response.json()

    if data['result'] == 'success':
        return data['conversion_result']
    else:
        print("Conversion failed:", data)
        return None

def main():
    print("Welcome to Currency Converter 💱")
    try:
        amount = float(input("Enter amount: "))
        from_curr = input("From currency (e.g., USD): ").upper()
        to_curr = input("To currency (e.g., INR): ").upper()

        result = convert_currency(amount, from_curr, to_curr)
        if result:
            print(f"{amount} {from_curr} = {result:.2f} {to_curr}")
        else:
            print("Conversion failed.")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
