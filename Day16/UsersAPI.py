import requests
url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
response.raise_for_status()
print("Status code: ", response.status_code)
data = response.json()
print("Name: ", data["name"])
print("Username: ", data["username"])
print("Email: ", data["email"])