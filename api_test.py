import requests

headers = {
    "User-Agent": "Ravi=Architect-Training"
}

response=requests.get("https://fakestoreapi.com/products/2", headers=headers)

print("Status Code:",response.status_code)
print("Response Body:",response.json())

