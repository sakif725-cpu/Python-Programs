#12 char, no space, no number
username = input("Enter username: ")
if len(username) > 12:
    print("username can not contain more than 12 characters")

elif  not username.find(" ") == -1:
    print("Username can not contain space")
    
elif not username.isalpha():
    print("username can not contain numerical value")

else:
    print(f"Welcome {username}")
    
space = username.find(" ")
print(space)