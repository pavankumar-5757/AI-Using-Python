import requests
url = "https://dog.ceo/api/breeds/image/random"
response = requests.get(url)
print("Status Code: ", response.status_code)
data = response.json()
print("Dog image url: ", data["message"])