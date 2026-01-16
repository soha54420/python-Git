''#dictionary = collection of {key : value} pairs
#             ordered and chamgeable n no duplications

'''capitals = {"USA"    : "Washington D.C.",
            "India"  : "New Delhi",
            "China"  : "Beijing" ,
            "America": "NYC (meri marzi ehehe)",
            "Russia" : "Moscow"}'''

'''print(dir(capitals)) #attributes n methods
print(help(capitals)) # description of dir'''

#print(capitals.get("USA"))       #OUTPUT :- Washington D.C.
#print(capitals.get("India"))     #          New Delhi
#print(capitals.get("Japan"))     #          None        

#if capitals.get("Japan")   :
#   print("This cap exists")
#else :
#    print("It doesn't exist ")    #o/p :- It doesn't exist 

#capitals.update({"Germany" : "Berlin"})
#capitals.update({"USA" : "Detroit"})
#capitals.pop("USA")
#capitals.popitem() #deletes recent item
#capitals.clear()

'''#keys = capitals.keys()
for key in capitals.keys():
 print(key)
#OUTPUT :- USA
India
China
America
Russia'''

'''#values = capitals.values()
for value in capitals.values():
 print(value)       

#OUTPUT :- Washington D.C.
#New Delhi
#Beijing
#NYC (meri marzi ehehe)
#Moscow  ''' 

'''items = capitals.items()
for key,value in capitals.items():
    print(f"{key} : {value}")

#OUTPUT :-
USA : Washington D.C.
India : New Delhi
China : Beijing
America : NYC (meri marzi ehehe)
Russia : Moscow'''''

#----------------CONCESSION STAND PROGRAM----------------

menu = {"pizza" : 300 ,
        "lasagnia" :238,
        "soda": 150 ,
        "chips": 145 ,
        "lemonade ": 128 ,
        "fries" : 190,
        "SHAWARMA": 110,
        "shawarma ":120 ,
        "popcorn":200 }

cart = []
total = 0

print("-----------MENU----------------")
for key ,value in menu.items():
    print(f"{key :8} : Rs.{value:.2f}")
print("------------------------------")

while True:
    food = input("select an item (q to quit) :").lower()
    if food == "q":
        break 
    elif menu.get(food) is not None :
        cart.append(food)

print("--------------UR CARTT--------------")
for food in cart :
    total += menu.get(food)
    print(food,end =" ")

print()
print(f"Total is : Rs.{total:.2f}")
    
'''OUTPUT :-
-----------MENU----------------
pizza    : Rs.300.00
lasagnia : Rs.238.00
soda     : Rs.150.00
chips    : Rs.145.00
lemonade  : Rs.128.00
fries    : Rs.190.00
SHAWARMA : Rs.110.00
shawarma  : Rs.120.00
popcorn  : Rs.200.00
------------------------------
select an item (q to quit) :pizza
select an item (q to quit) :lasagnia
select an item (q to quit) :soda
select an item (q to quit) :popcorn
select an item (q to quit) :shawarma
select an item (q to quit) :q
--------------UR CARTT--------------
pizza lasagnia soda popcorn 
Total is : Rs.888.00'''