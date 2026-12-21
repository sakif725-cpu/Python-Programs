name = input("Enter your name: ")
length = len(name)
print(length)

#find return the index
addr = name.find('a')
print(addr)

name = name.upper()
print(name)

#counts the no of mentioned character
name = name.count('F')
print(name)

name = name.replace('F','*')