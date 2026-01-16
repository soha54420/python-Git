#object = bundle of attributes(variables) n methods(functions)
# you need "class" to create many obj
#class = blueprint uded to design structure/layout of obj
#46 (06:32:32) python object oriented programming 🚗
#47 (06:44:50) class variables 🎓
#48 (06:53:06) inheritance 👨‍👦‍👦
#49 (07:00:02) multiple inheritance 🐟
#50 (07:08:04) super() 🔴
#51 (07:21:10) polymorphism 🎭
#52 (07:29:15) duck typing 🦆
#53 (07:33:34) static methods ⚡
#54 (07:39:31) class methods 🏫
#55 (07:46:16) magic methods 🌟

'''from car import Car #we've created diff main file Car.py and imported here


car1 = Car ("corvette",2029,"Wine",False)
car2 = Car ("pagani",2026,"Ash Grey",True)

#print(car2.model)
#print(car2.year)
#print(car2.color)
#print(car2.for_sale)

car1.drive()
car2.stop()
car1.decsribe()'''

'''#class variables shared among instance of class defined outside constructor

class Student:

    class_year = 2027 #class variable
    numstudent = 0

    def __init__(self,name,age):
        self.name = name
        self.age = age
        Student.numstudent += 1 #method class var accessing 

s1 = Student("Harry",25)
s2 = Student("Hermania",35)
s3 = Student("llaa",45)
s4 = Student("ansu",33)

#print(s2.name)
#print(s1.age)
#print(Student.class_year) #accesing using class name instead of variable

print(f"My grad class of yr {Student.class_year} has sno : {Student.numstudent} lore")'''

'''#inheritance

class Color:
    def __init__(self, name):
        self.name = name
        self.is_exist = True

    def shade(self):
        print(f"{self.name} shade color")

    def feel(self):
        print(f"{self.name}this color is felt ")

class Red(Color):
    def meow(self):
        print("Rewrd")

class Wine(Color):
    def meow(self):
        print("wyawnnine")

class Green(Color):
    def meow(self):
        print("grenewole")


Red = Red(f"redlight")
Wine = Wine("wSwiz")
Green = Green("gIron")

print(Red.name) #accessing obj
print(Red.is_exist)
Red.shade() #accessing methods 
Red.meow()
Green.meow()
Wine.meow()
Wine.feel()
Green.shade()

OUTPUT :-redlight
True
redlight shade color
Rewrd
grenewole
wyawnnine
wSwizthis color is felt 
gIron shade color

#multiple and multilevel inheritance argh lookintoitsimpledum'''


'''#super classsssssssssssss

class Shape:
    def __init__(self,color,is_filled):
        self.color = color
        self.is_filled = is_filled
            


class Circle(Shape):
    def __init__(self,color,is_filled,radius):
        super().__init(color,is_filled)
        self.radius = radius

class Square(Shape):
    def __init__(self,color,is_filled,width):
        super().__init(color,is_filled)
        self.width = width

class Triangle(Shape):
    def __init__(self,color,is_filled,width,height):
        super().__init(color,is_filled)
        self.width = width
        self.height = height

circle = Circle(color="red", is_filled=True, radius=3)
square = Square(color="red", is_filled=True, radius=3)

print(Square.color)'''


            

'''MAGIC METHODDD 😎 '''
#dunder method they're built in operation 
# tht allow developers to define or customize obj behaviour

class Book:

    def __init__ (self,title,author,pg):
        self.title = title
        self.author = author
        self.pg = pg

    def __str__(self): #dunder string
        return f" '{self.title}' by {self.author} "
    
    def __eq__(self, other): #to check if equal 
        return self.title == other.title and self.author == other.author
    
    def __lt__ (self,other):
        return self.pg < other.pg
    
    def __gt__ (self,other):
        return self.pg > other.pg
    
    def __add__ (self,other):
        return f"{self.pg + other.pg} pages in total after addn"

    def __contains__(self,keyword):
        return keyword in self.title or keyword in self.author 

    def __getitem__(self,key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "pg":
            return self.pg
        else :
            f"Key {key} wa not found"

book1 = Book("Harry potter and philospoher stone","J.K Rowling",223)
book2 = Book("The Habit","J.R.R Tolkein",345)
book3 = Book("One Indian Girl","Chetan Bhagat",423)
book4 = Book("One Indian Girl","Chetan Bhagat",423)

#print(book3)
#print(book3 == book4)
#print(book1 < book2)
#print(book2 > book3)
#print(book2 + book3)
#print("Chetan" in book3)
print(book1['author'])
print(book1['title'])
print(book1['pg'])
print(book1['sense'])


