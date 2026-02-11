import requests

country_name = input("Введіть назву країни англійською: ")

url = f"https://restcountries.com/v3.1/name/{country_name}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()[0]
    print("Країна:", data["name"]["common"])
    print("Столиця:", data["capital"][0])
    print("Регіон:", data["region"])
else:
    print("Країну не знайдено")
