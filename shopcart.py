'''#nested loop = a loop within a loop (outer , inner)

for i in range(1,4):
  for x in range(1,10):
    print(x , end= "")
  print((f" outer {i}"))

#example 2
rows = int(input("enter no. of rows : "))
col  = int(input("Enter no. of columns :"))
symbol = input("Enter a symbol to use : ")

for x in range(rows):
  for y in range(col):
    print(symbol , end ='')
  print()'''

#COLLECTION = single "variable" tht holds multiple values
#LIST = [] ordered , mutable , allows duplicate elements
#SET = {} unordered , mutable , no duplicate elements
#TUPLE = () ordered , immutable , allows duplicate elements

#fruits = {"apple" , "banana" , "cherry","kiwi","apple","strawbs " }

'''******************LIST OPERATIONS***************
#for fruit in fruits:
  #print(dir(fruit)) #to see all methods available for the list
  #print(help(fruit))
#print(len(fruits))
#print("pineapple" in fruits) #check if pineapple is in the list
fruits[2] = "pineapple" #change apple to pineapple
for fruit in fruits:
   print(fruit)
#fruits.append("orange") #add orange to the list
#fruits.remove("banana") #remove banana from the list
#fruits.sort() #sort the list in alphabetical order
#fruits.reverse() #reverse the order of the list
#fruits.insert(1,"blueberry") #insert blueberry at index 1
#fruits.clear() #clear the list
#fruits.index("apple") #get the index of apple
print(fruits.count("apple")) #count how many apples are in the list
print (fruits)'''

'''*************SET OPERATIONS************** 

print (fruits)
#no indexing in sets cuz they are unordered '''

'''************TUPLES OPERATIONS******************'''
#COUNT INDEX

'''SHOPPINGGG CARTTT PROGRAM'''
foods = []
prices = []
total = 0

while True:
  food = input("enter food to buy (q to quit):")
  if food.lower() == "q":
   break
  else:
    price = float(input(f"Enter price of a {food} : $"))
    foods.append(food) #idk wht error argh
    prices.append(price)
     

print("---ur cart---")

for food in foods:
  print(food)

for price in prices:
  total += price


print(f"ur total is ${total}")
  