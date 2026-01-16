#56 (07:59:51) @property ⚙️
#57 (08:07:33) decorators 🎊
#58 (08:14:57) exception handling 🚦
#59 (08:20:46) file detection 🕵️‍♂️
#60 (08:27:47) writing files ✍
#61 (08:41:33) reading files 🔍
#62 (08:48:29) dates & times 📅


'''#property = decorater used to define
#  gives you getter,setter, and deleter method

class Rect:
    def __init__(self,width,height):
        self._width = width
        self._height = height 

    @property #getter method to read
    def width(self):
        return f"{self._width:.1f} cm"
    
    @property #getter method
    def height(self):
        return f"{self._height:.1f} cm"
    
    @width.setter  #setter methods to write
    def width(self,new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater thab zero")

    @height.setter
    def height(self,new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("height must be greater thab zero")

    @width.deleter
    def width(self):
        del self._width
        print("Width ha sbeen deleted")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")

rectangle = Rect(3,4)

rectangle.width = 5
rectangle.height = -1

del rectangle.width
del rectangle.height 

#print(rectangle.width)
#print(rectangle.height)'''

'''#decorator = a function that extends behaviour of other function 
# w/o modifying base functn (pass base functn as an arg to decorator)

def add_sprinkles(func):
    def wrapper(*args,**kwargs): #only accepts parameters of args and kwargs
        print("U add sprinkles >.<")
        func(*args,**kwargs)
    return wrapper 

def add_fudge(func):
    def wrapper(*args,**kwargs):
        print("You add choclate brownie fudge yum existing person 🤓")
        func(*args,**kwargs)
    return wrapper

@add_sprinkles
@add_fudge
#base func
def get_ice_cream(flavour):
    print(f"🍨🍧🍦Herez your {flavour} icecreammmm🐳")

get_ice_cream("Tiramissu") 

#OUTPUT :- U add sprinkles >.<
#You add choclate brownie fudge yum existing person 🤓
#🍨🍧🍦Herez your Tiramissu icecreammmm🐳'''

'''#exception = interruots normal flow of program
#           (ZerodivisionError , TypeError ,ValueError)
#          1.try, 2.except , 3.finally

#int("pizzza")
#1/0

try:
    num = int(input("Enter number : "))
    print(1/num)
except ZeroDivisionError:
    print("You can't divide by zero BAKA")
except ValueError:
    print ("Enter only numbers!")
finally:
    print("Do some cleanup")'''

'''#file detection 

import os

#file_path = "test.txt" # not reletive file path
file_path = "C:\\Users\\Soha\\OneDrive\\Desktop\\test" *****#reletive file path(use \\ or /)

if os.path.exists(file_path):
    print(f"the location '{file_path}' exists") #you made a text file at desktop and go to properties copy file path add ur filr name i.e test.txt

    if os.path.isfile(file_path): #executes if it is file (made a text file)
        print("That is a filee")
    elif os.path.isdir(file_path): #executes if directory (made folder)
        print("i.e Directory")
else:
    print("location doesn't exist")

#o/p :- the location 'test.txt' exists'''

'''#python writing files(.txt, .json {key:value} pair file , .csv (comma seperated values))

import json
import csv

#txt_data = "Shawarma"
#emp = ["gringer" , "potter", "weasley", "malfoy"]


#json
#employee = {
#    "name" : "malfoy",
#    "age" : 21,
#    "job" : "villian"
#}

employees = [["Name", "Age", "Job"],
            ["Spongebob", 28 , "Chef"],
            ["Sandy", 24, "unemployed"],
            ["Patrick", 28 , "Scientist"]]

file_path = "C:/Users/Soha/OneDrive/Desktop/outputcsv.csv" #******absolute file path

try:
    with open(file=file_path , mode="a") as file : # w to write , x , a= append add
        #file.write("\n " + emp) # \n new line char
        #for employee in emp : fpr list emp []
         #   file.write(employee + "\n")
        #json.dump(employee , file , indent= 3)

        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row) # to display o/p or else the file is empty
        print(f"csv file '{file_path}' was created ")
except FileExistsError:
    print("That File already exists")

    #look at desktop for files created if deleted then run and create and delete again 🫡
'''

'''#pythonn reading files (.txt, .json, .csv)

#import json 
import csv
#file_path = "C:/Users/Soha/OneDrive/Desktop/output.txt"
#file_path = "C:/Users/Soha/OneDrive/Desktop/output.json"
file_path = "C:\\Users\\Soha\\OneDrive\\Desktop\\outputcsv.csv"

try:
    with open(file_path , "r") as file :
        #content = file.read() #to read txt
        #content = json.load(file)
        content = csv.reader(file)
        for line in content:
            print(line)
        #print(content)
except FileNotFoundError: #if error occured
    print(" Tht file wasn't found")'''

#date and time

import datetime

date = datetime.date(2026,1,1)
today = datetime.date.today() #2026-01-01

time = datetime.time(12,30,0)
time_rn = datetime.datetime.now() #2026-01-01 21:45:56.094156

time_rn = time_rn.strftime("%H:%M:%S  %m-%d-%Y") #21:48:53  01-01-2026

#print(today)
#print(time)
#print(time_rn)

target_datetime = datetime.datetime(2030,1,2,12,39,1) #target date has NOT passed
current_datetime = datetime.datetime.now()

if target_datetime< current_datetime:
    print("Target date has passed")
else:
    print("target date has NOT passed") 