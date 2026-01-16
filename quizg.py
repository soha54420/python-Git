#2d list i.e list made up of list  

'''groceries = [["apple" ,"banana","orange"],
             ["chicken","fish"],
             ["carrot","spinach","potatoes"]]
#print(groceries[1][2])
for collection in groceries:
    for food in collection:
        print(food, end=" ")
    print()    '''

#keypad

'''num_pad =((1,2,3),
          (4,5,6),
          (7,8,9),
          ("*",0,"#"))

for row in num_pad:
    for num in row:
        print(num,end=" ")
    print()'''

#quizgameeee

Que =("How many bones in human body ?:",
      "What is ur fav palnet?:",
      "How many star in the universe ?:",
      "Which animal lays the largest eggs ?:",
      "Where are alien from ?:")

options =(("A.112" ,"B.206" ,"C.192" ,"D.0"),
          ("A.Earth" ,"B.Mars" ,"C.Saturn" ,"D.ME"),
          ("A.Uncountable " ,"B.somewhat " ,"C.none" ,"D.idk"),
          ("A.Whale" ,"B.Dinosaur" ,"C.Human" ,"D.Ostrich",),
          ("A.Home " ,"B.Earth " ,"C.Ziootopiya" ,"D.Disney "))

ans =("B" , "D" , "A", "D" , "C")
guesses =[]
score = 0
Que_num = 0

for question in Que:
    print("-------------------------------------------")
    print(question)
    for option in options[Que_num]:
        print(option)

    guess = input("Enter ( A , B , C , D ):")
    guesses.append(guess)
    if guess == ans [Que_num]:
        score += 1
        print("CORRECT!")
    else :
        print("INCORRECT 😒 ")
        print(f"{ans[Que_num]} is the correct answer ")    
    Que_num += 1 

print("-------------------------------------------")
print("                  RESULTS                  ") 
print("-------------------------------------------") 

print("answers :",end ="")
for answer in ans:
    print(answer , end =" ")
print()

print("guesses :",end ="")
for guess in guesses:
    print(guess , end =" ")
print()

score = int (score / len(Que) * 100)
print(f"Your score is : {score} %")
   

'''OUTPUT:
-------------------------------------------
How many bones in human body ?:
A.112
B.206
C.192
D.0
Enter ( A , B , C , D ):B
CORRECT!
-------------------------------------------
What is ur fav palnet?:
A.Earth
B.Mars
C.Saturn
D.ME
Enter ( A , B , C , D ):D
CORRECT!
-------------------------------------------
How many star in the universe ?:
A.Uncountable 
B.somewhat
C.none
D.idk
Enter ( A , B , C , D ):D
INCORRECT 😒 
A is the correct answer
-------------------------------------------
Which animal lays the largest eggs ?:
A.Whale
B.Dinosaur
C.Human
D.Ostrich
Enter ( A , B , C , D ):D
CORRECT!
-------------------------------------------
Where are alien from ?:
A.Home
B.Earth
C.Ziootopiya
D.Disney
Enter ( A , B , C , D ):C
CORRECT!
-------------------------------------------
                  RESULTS
-------------------------------------------
answers :B D A D C
guesses :B D D D C
Your score is : 80 %'''