#for loop = executes a b;ock of code a fixed no. of times .
#         = iterates over a sequence (like a list ,tuple ,dict ,set ,string)

'''for x in range(0,10,2):  #start ,stop ,step
    print(x)
print("Happy nyc")
#output :- 0 2 4 6 8 Happy nyc


credit_card = "1234-2345-6778-8901"
for x in credit_card :
    print(x)
#output :- 1 2 3 4 - 2 3 4 5 - 6 7 7 8 - 8 9 0 1

for x in range (1,21):
    if x == 13:
        break #exits the loop completely
        #continue #skips the current iteration and continues with the next
        #output :- 1 2 3 4 5 6 7 8 9 10 11 12 14 15 16 17 18 19 20
    else:
        print(x)
        #output for break :- 1 2 3 4 5 6 7 8 9 10 11 12'''

#*****countdown timer******

import time

my_time = int(input("Enter seconds :"))

for x in range(my_time , 0 , -1): #countdown from my_time to 1 n -1 for each iteration
    sec = x % 60                  #mod stores remainder
    min = int (x/60) % 60
    hours = int(x/3600) 
    print(f"{hours:02}:{min:02}:{sec:02}") #02 = 2 digit format
    time.sleep(1)                          #pauses the program for given no. of seconds

print("Out of time") 
#output :- Enter seconds :5                      output :- for x in reversed(range(0 , my_time)): #reversed
#0    (for norm for x in range(0 , my_time))       #5   
#1                                                 #4  
#2                                                 #3
#3                                                 #2
#4                                                 #1
#Out of time


