#while loop = executes some code WHILE some condition remains true

#name = input("Enter ur name :")
#age = int(input("Enter ur age :"))
#animal = input("Enter ur animal u like (q to quit) :")

'''while name == "":
    print("You didn't enter ur name ")
    name = input("Enter ur name :") #if not defined infinite loop occurs

print(f"Hello {name}")'''

'''while age < 0:
    print("Age can't be -ve n less than zero")
    age = int(input("Enter ur age :"))
print(f"ur {age} years old")

output :- Enter ur age :-1112
Age can't be -ve n less than zero
Enter ur age :12
ur 12 years old'''

'''while not animal == "q":
    print(f"fav food {animal} :")
    animal = input("Enter ur animal u like (q to quit) :")

print("bye")'''

#********python compound interest calculator************

principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter principle amount : "))
    if principle < 0:
        print("principle can't be less then zero ")
    else :
        break

while True:
    rate = float(input("Enter rate :"))
    if rate < 0 :
        print("rate can't be less then zero ")
    else :
        break

while True:
    time = int(input("Enter time :"))
    if rate < 0 :
        print("time can't be less then zero ")
    else :
        break

total = principle * pow((1 + rate / 100),time)
print(f"Balance after {time} year's : ${total:.4f}")
