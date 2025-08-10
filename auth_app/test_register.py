import requests
import json

url = "http://127.0.0.1:8000/api/auth/register/"
payload = {
    "username": "testuser1",
    "email": "test1@example.com",
    "password": "testpass123",
    "password2": "testpass123",
    "first_name": "Test",
    "last_name": "User"
}
headers = {
    "Content-Type": "application/json"
}

response = requests.post(url, headers=headers, data=json.dumps(payload))

print("Status Code:", response.status_code)
print("Response:", response.json())