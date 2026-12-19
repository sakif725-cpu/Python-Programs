print("Select converter")
print("1. Kg to gm")
print("2. gm to kg")
converter_chocie = input("> ")
if (converter_chocie == '1'):
    value_kg = float(input("Enter Quantity (in KG): "))
    value_gm = value_kg * 1000.0
    print(f"Converted Value: {value_gm} gm")
elif (converter_chocie == '2'):
    value_gm = float(input("Enter Quantity (in gm): "))
    value_kg = value_gm / 1000.0
    print(f"Converted Value: {value_kg} kg")
else:
    print("Invalid user choice!")