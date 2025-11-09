import requests

def login():
    payload={"username": "mor_2314", "password": "83r5^_"}
    res=requests.post("https://fakestoreapi.com/auth/login", json=payload)
    token=res.json()['token']
    return token

def get_user_details(token):
    headers = {"Authorization": f"Bearer {token}"}
    res=requests.get("https://fakestoreapi.com/users/1",headers=headers)
    return res.json()

token = login()
print("Token:", token)

user_data=get_user_details(token)
print("User Details:", user_data)