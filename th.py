#-------------function = a block of code------------------
# place() after function name to invoke it

'''def hbd(name , age):
    print(f"Happy Birthday to {name}!")
    print("Happy Birthday Dear Friend")
    print(f"You're {age} years buddha sabjzi!")
    print()

hbd("sohaha", 25)
hbd("momi", 30)
hbd("bhai", 35)
--------------------------------------------------------
def diplay_invoice(username, amount ,due_date):
    print(f"Bues dias  {username}")
    print(f"Your bill of : ${amount:.2f} is due on : {due_date}")
    print()

diplay_invoice("sohaha", 250.75, "2026-01-15")'''

#return statement = used to end function and send back a value

'''def add(x, y):
    result = x + y
    return result

def sub(x, y):
    result = x - y
    return result

def mul(x, y):
    result = x * y
    return result

def div(x, y):
    result = x / y
    return result

print(add(10, 5))
print(sub(13, 5)) 
print(mul(13, 5))   
print(div(13, 5)) ''' 

'''def create_name(first , last):
    first = first.capitalize() #capitalize first letter
    last = last.capitalize()    
    return first + " " + last    

full_name = create_name("spongebob", "sqpants")

print(full_name)'''

'''#----------------------------------------------------
#default arguments = default value for parameter if no argument is passed

#                  1.positional 2.DEFAULT 3.keyword 4.arbitary

def net_price(list_price,discount=0,tax=0.05):
    return list_price * (1 - discount) * (1 + tax)

print(net_price(500))               #using default discount and tax
print(net_price(500, 0.1))          #using default tax
print(net_price(500,0.1,0))     #using default discount'''

'''import time 

def count(end, start=0):
    for x in range(start, end + 1):
        print(x)
        time.sleep(0.5)  #pause for 0.5 seconds
    print("done!")

count(13,6) #using positional arguments
#count(13)   #using default start value'''

#-------------KEYWORD ARGUMENTS------------------
#an argument preceded by an identifier 

#def hello(greeting,title , name):
#    print(f"{greeting} {title} {name}!")

#hello("heloo","Spoongebob")          #positional arguments
#hello(name="Patrick", greeting="Hi",title="Spongebob") #keyword arguments


'''def get_phone(country,area,first,last):
    return f"+{country} ({area}) {first}-{last}"

phone_num = get_phone(area=555, country= 1, first= 123 , last= 4567 )
print(phone_num)'''

'''#-------------*args & **kwargs------------------
#*args = allows function to accept any number of positional arguments   
def add(*args):
    total = 0
    for number in args:
        total += number
    return total
print(add(1,2,3,4,5))

#**kwargs = allows function to accept any number of keyword arguments
def print_address(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_address(street="123 Main St", city="Anytown", state="CA", zip="12345")'''


#----exercise----------
def shipping_label(*args,**kwargs):
    for arg in args :
        print(arg , end=" ")
    print()
    
    print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')} {kwargs.get('state')} {kwargs.get('zip')}")

shipping_label("Dr.","John","Doe","2",
                street="123 Main St",
                city="Anytown", 
                state="CA", 
                zip="12345")

#31 (03:52:12) functions 📞
#32 (04:02:50) default arguments 👍 
#33 (04:08:56) keyword arguments 🗝️
#34 (04:15:40) *args & **kwargs 📦
