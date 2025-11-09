from auth_service import authenticate
from user_service import get_user_details

#Step1: Login
token=authenticate("ravi","123")
print("Token: ", token)

#Step2: Use Token to fetch User Data
user = get_user_details(token)
print("User Details: ",user)