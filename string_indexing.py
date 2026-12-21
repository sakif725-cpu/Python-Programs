num = "1234-5678-9012"
print(num[0])
print(num[0:4])
print(num[:4])
print(num[5:9])
print(num[10:14])
print(num[5:])
print(num[-1])
print(num[:-5])

last_digits = num[-4:]
print(f"XXXX-XXXX-{last_digits}")

#print every second character of the string
print(num[::2])
#reverse
print(num[::-1])
#real full
print(num[0::])