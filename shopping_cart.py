items = []
prices = []
total = 0

while True:
    product = input("Enter the product you want to buy (q to quit): ")
    
    if product.lower() == 'q':
        break
    else:
        price = float(input(f"Enter the price of {product}: "))
        items.append(product)
        prices.append(price)
        
print("Shopping Cart 🛒:")        
for item in items:
    print(item, end=" ")  
for price in prices:
    total += price   
print()  
print("-------------")    
print(f"Total Amount ${total}") 