num1 = float(input(""))
num2 = float(input(""))
userInput = input("Select operator: + | - | x | / | %: ")
if userInput == '+':
    result = num1 + num2
    print(f"{num1}+{num2}: {result}")
elif userInput == '-':
    result = num1 - num2
    print(f"{num1}-{num2}: {result}")
elif userInput == '*':
    result = num1 * num2
    print(f"{num1}*{num2}: {result}")
elif userInput == '/':
    if num2 == 0:
        print("Not Defined!")
    else:
        result = num1 / num2
        print(f"{num1}/{num2}: {result}")
elif userInput == '%':
    result = num1 % num2
    print(f"{num1}%{num2}: {result}")