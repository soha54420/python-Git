#logical operator(and,or,not)
'''temp = 999
is_sunny = True

if temp >=0 and is_sunny:
    print("Its Cold outside ")
    print("Its sunny ")
elif temp<=15 and is_sunny:
    print("its hot ") 
    print("Its sunny ") 
elif temp>90 and is_sunny:
    print("get a nap")
    print("its sunnya")'''

#conditional operator(ternary operator) :-
#  X if condition else Y

num = 10
a = 13
b = 109
age = 2
temperature = 2
mental_status = "healthy"

print("Positive" if num > 0 else "Negetive")

'''result = "Even" if num % 2 == 0 else "Odd"
print(result)
print("Positive" if num > 0 else "Negetive")'''

'''max_num = a if a > b else b
print(max_num)'''

'''status = "Adult" if age > 18 else "Teen"
print(status)'''

'''gfdg = "Hot" if temperature > 5 else "Cold"
print(gfdg)'''

lvl = "CALM 🤷‍♂️ " if mental_status == "healthy" else "U'll figure it OUT!"
print(lvl)
