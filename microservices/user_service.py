def get_user_details(token):
    if token=="Token_ABC_123":
        return {"name":"Ravi Kiran", "role": "Solution Architect trainee"}
    else:
        return {"error": "Invalid token"}