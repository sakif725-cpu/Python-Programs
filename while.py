'''name = input("Enter your name: ")
while name == "":
    print("You did not enter your name")
    name = input("Enter your name: ")
print(f"Hello {name}")'''
number = int(input("enter a number between 1 and 10 (q to quit)"))
while number < 1 or number > 10:
    print("Choose valid number in range!")
    number = int(input("enter a number between 1 and 10 (q to quit)"))
print(f"The number is {number}")