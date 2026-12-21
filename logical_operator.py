'''
isCharged = False
isBooted = True
pin = 12345
if isCharged and isBooted:
    
    pin = input("enter pin to unlock your phone ")
    
    if pin == "12345":
        print("Welcome to phone")
    else:
        print("Incorrect pin!")
else:
    print("Check charge or boot status")

'''

# authentication 
isConnected = True
isMITMdetected = True
username = input("Username: ")
password = input("Password: ")
if isConnected:
    print("Connecting.........")
else:
    print("Couldn't establish connection!")
if username == "admin" and password == "password":
    print("welcome to dashboard")
else:
    print("Incorrect username or password!")