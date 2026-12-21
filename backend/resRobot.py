import requests
response = requests.get("https://api.resrobot.se/v2.1/trip?format=json&originId=740000001&destId=740000003&accessId=")

print(response.status_code)
print(response.json())

print()