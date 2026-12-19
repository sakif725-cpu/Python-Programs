age = float(input("Enter your age: "))
if 0 < age < 150:
    if age >= 68:
        print("You are eligible to be the pm")
    elif age >= 60:
        print("You are eligible for president")
    elif age >= 18:
        print("You are an adult citizen of India")
    else:
        print("You are a minor")
else:
    print("Enter valid age range")
