#shopping cart program
#bill generation
print("Welcome to sab 50ka")
price = 50;
name = input("Enter your name: ")
product =  input("Enter the product name: ")
quantity = int(input("Quantity: "))
total_amount = quantity * price
print(f"Name: {name}")
print(f"Purchased Items: {product}")
print(f"Quantity: x{quantity}")
print(f"Total Amount to Pay: {total_amount}")
print("Thanks for shopping")