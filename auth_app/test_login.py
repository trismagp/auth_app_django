import requests
import json

url = "http://127.0.0.1:8000/api/auth/login/"
payload = {
    "username": "testuser",
    "password": "testpass123"
}
headers = {
    "Content-Type": "application/json"
}

response = requests.post(url, headers=headers, data=json.dumps(payload))

print("Status Code:", response.status_code)
print("Response:", response.json())