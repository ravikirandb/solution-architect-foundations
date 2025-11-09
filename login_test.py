import requests

payload = {
    "username": "mor_2314",
    "password": "83r5^_"
}

login_response=requests.post("https://fakestoreapi.com/auth/login", json=payload)

token = login_response.json()['token']
print("Your token:", token)

headers = {
    "Authorization": f"Bearer {token}"
}

user_response=requests.get("https://fakestoreapi.com/users/1", headers=headers)


print("User Data:",user_response.json())
