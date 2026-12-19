isRunning = True
while isRunning:
    print("Select converter")
    print("1. Celcius to Fahrenheit")
    print("2. Fahrenheit to Celcius")
    print("3. Exit")

    converter_chocie = input("> ")
    if (converter_chocie == '1'):
        value_celcius = float(input("Enter tempreature (in degree celcius): "))
        value_fahrenheit = (value_celcius*9)/5 + 32
        print(f"Converted Value: {value_fahrenheit} F")
        print("---------------------------------------")
    elif (converter_chocie == '2'):
        value_fahrenehit = float(input("Enter tempreature (in fahrenheit): "))
        value_celcius = 5/9*(value_fahrenehit-32)
        print(f"Converted Value: {value_celcius} C")
        print("---------------------------------------")
    elif (converter_chocie == '3'):
        print("Bye!")
        print("---------------------------------------")
        isRunning = False
    else:
        print("Enter a valid user chocie")
        print("---------------------------------------")
    


