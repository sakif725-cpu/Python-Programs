# I = A - P
# A = P(1 + r/n)^t
Principal = float(input("Enter principal: "))
Rate = float(input("Enter rate of interest: "))

Time = float(input("Enter the number of years: "))

Amount = Principal*(pow((1 + (Rate/100)),Time))

Interest = Amount - Principal

print(f"Compound Interest: {Interest:.3f}")