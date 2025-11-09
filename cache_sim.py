cache={}

def fetch_user_from_db(user_id):
    print("Fetching from DATABASE...")
    return {"id":user_id,"name":"Ravi Kiran","role":"Architect Trainee"}

def get_user(user_id):
    if user_id in cache:
        print("Fetching from Cache...")
        return cache[user_id]
    else:
        data= fetch_user_from_db(user_id)
        cache[user_id]=data
        return data

print(get_user(1)) #First call DB
print(get_user(1)) #Second call Cache