import random

servers=["Server1","Server2","Server3"]

for request in range(1,11):
    selected_server=random.choice(servers)
    print(f"Request {request} handled by {selected_server}")