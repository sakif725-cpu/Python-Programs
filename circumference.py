import math

'''
pi = math.pi;
r = float(input("Enter the radius of circle: "))
circumference = 2*pi*r
area = pi * r * r
print(f"Circumference: {round(circumference,4)}")
print(f"Area: {round(area,4)}")
'''

#to calculate the hypotenus
'''
a = float(input("Enter the side a: "))
b = float(input("Enter the side b: "))
#c = pow((),0.5)
c = math.sqrt(pow(a,2) + pow(b,2))
print(c)
'''
# x = (-b +- sqrt (b^2 - 4ac ))/2a
# input a,b,c
# sqrt b^2 - 4ac

a = float (input("Enter the value of a: "))
b = float (input("Enter the value of b: "))
c = float(input("Enter the value of c: "))
x = math.sqrt(pow(b,2)-4*a*c)
y1 = (-b + x)/2*a
y2 = (-b - x)/2*a
print(f"y1 = {y1} and y2 = {y2}")