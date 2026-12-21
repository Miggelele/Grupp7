import requests

url = "https://nominatim.openstreetmap.org/search"

params = {
    "q": "Malmo Arena, Sweden",
    "format": "jsonv2",
    "limit": 1
}

headers = {
    "User-Agent": "APITest/1.0"
}

response = requests.get(url, params=params, headers=headers)

print(response.status_code)
print(response.json())