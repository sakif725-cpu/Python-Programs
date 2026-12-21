import math
pi = math.pi
print(pi)
print(f"The value of pi is {pi:.2f}")
price1 = 5767.903
price2 = -4983.924
price3 = 1567.913
print(f"The price is ${price1:.4f}")
print(f"The price is ${price2:.4f}")
print(f"The price is ${price3:.4f}")

print(f"The price is ${price1:020}")
print(f"The price is ${price2:020}")
print(f"The price is ${price3:020}")

print(f"The price is ${price1:<10}")
print(f"The price is ${price2:<10}")
print(f"The price is ${price3:<10}")

print(f"The price is ${price1:>10}")
print(f"The price is ${price2:>10}")
print(f"The price is ${price3:>10}")

print(f"The price is ${price1:^10}")
print(f"The price is ${price2:^10}")
print(f"The price is ${price3:^10}")

print(f"The price is ${price1:+.4f}")
print(f"The price is ${price2:+.4f}")
print(f"The price is ${price3:+.4f}")

print(f"The price is ${price1:+,.4f}")
print(f"The price is ${price2:+,.4f}")
print(f"The price is ${price3:+,.4f}")