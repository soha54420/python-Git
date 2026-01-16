'''friends = 13


#friends = friends + 1
#friends += 1
#friends -= 2
#friends = friends * 3
#friends *=3
#friends /= 2
#friends = friends** 2
#friends **= 2
remainder = friends % 2
print(remainder)'''

#built in maths functn

'''x = 3.14
y = 4
z = 13

#result = round(x)
#result = abs(y)
#result = pow(4,3)
#result = max(x,y,z)
#result = min(x,y,z)

#print(result)'''

#constants and functions of math class
'''import math 

x = 16.1
print(math.pi)
print(math.e)
result = math.sqrt(x)
result = math.ceil(x) #round up
result = math.floor(x) #round down

print(result)'''

#exercise - circumference of circle 
import math

#radius = float(input('enter radius of circle :'))

'''
circumference = 2 * math.pi * radius

print (f"circumference is : {round (circumference , 2)}")

area = math.pi * pow(radius,2)
print(f"The area of circle is {round(area,2)}")'''

#hypotense of rtri
a = float(input("Enter side A :"))
b = float(input("Enter side B :"))

c = math.sqrt(pow (a, 2) + pow (b, 2))
print(f"side of c: {c}")