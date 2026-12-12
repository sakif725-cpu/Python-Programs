time = "03.46AM"
print(f"Good Morning: {time}")
isAdmin = True;
username = "shakif"
password = "123"
if isAdmin: 
    
    user = input("Username: ")
    passwd = input("Password: ")

    if user == username and passwd == password:
        print(f"Welcome {username}")
    else:
        print("Auth Failed!")
    
else:
    print("Unauthorized!")

    