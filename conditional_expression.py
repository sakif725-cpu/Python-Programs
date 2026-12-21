'''num = 3;
print("even" if num%2 == 0 else "odd")
'''
username = "user"
password = "1234"
isAuthenticated = False
if username == "user" and password == "1234":
    isAuthenticated = True

access_role = "admin" if isAuthenticated else "enter valid credentials"
print(f"status: {access_role}")