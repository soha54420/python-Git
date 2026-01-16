#35 (04:30:33) iterables 🔂
#36 (04:37:04) membership operators 🔎
#37 (04:45:56) list comprehensions 📃
#38 (04:56:17) match-case statements 📆
#39 (05:02:13) modules 📨
#40 (05:08:51) scope resolution 🔬
#41 (05:14:22) if name == 'main': 📥

#----->  iterables = a onject ot collection tht can return its element one at a time ,
#                    allowing it to be iterated over in a loop 

'''num = (1,2,3,4,5)
#tuple
for element in (num) : 
    print(element , end =" - ")
    
fruits = {"apple","orange","banana","coconut"}
 #set
for fruit in fruits:
    print(fruit)

my_dict = { "A":1 , "B":2 ,"C":3 }
for key , value in my_dict.items():
    print(f"{key} = {value}")
'''
#membership operator = value found in sequence 
# in = if value is found within sequence true else false , not in = inverse of in  

'''word = "BANANA"

letter = input("Guess secret word: ")

if letter in word:
    print(f"there is {letter}")
else:
    print(f"{letter} was not found")

#OUTPUT :-Guess secret word: H
#         H was not found
 
- email = "Zira@gmail.com"

if "@" in email and "." in email:
    print("Valid email !")
else :
    print("Invalid email ")

#output :- Valid email !'''

#----list comprehension = concise way to create list in python
#           [expression for value in iterable if condition]

'''-- doubles =  [x * 2 for x in range(1,11)]
triples =  [y * 3 for y in range(1,11)]
square  =  [z * z for z in range(1,11)]

print(doubles)
print(square)


-- fruits = ["apple " ,"banana","orange"]
fruits = [fruit.upper() sfor fruit in fruits]
print(fruits)

-- numbers = [1,-2,-3,-4,-5,6,-13,21]
positive_num = [num for num in numbers if num >= 0]
negetive_num = [num for num in numbers if num <= 0]
even_num     = [num for num in numbers if num % 2 == 0]
odd_num      = [num for num in numbers if num % 2 == 1]

#print(positive_num)
print(odd_num)
#output :- [1, -3, -5, -13, 21]
'''
#----match case stmt (switch) : elif stmt with cases 

'''def is_weekend(day):
    match day.lower():
        case "saturday" | "sunday":
            return True
        case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
            return False
        case _:
            return "Invalid day"
        
print(is_weekend("friday"))
#output :- False'''

#---- modules = file containing python code (functions , classes , variables)
# import module_name 
#print(help("modules")) #list of all modules

#import math as m  #importing math module with alias 'm'
#print(m.sqrt(16))  #square root function from math module

#----variables scope = region of program where variable is recognized
#scope resolution = LEGB rule (local , enclosing , global , built-in)

'''def func1():
    x = 1
    print(x)  #local scope

def func2():
    print(x)  #global scope
x = 10
func1()
func2()
#output :- 1 10'''

