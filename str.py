#string methods (series of character)
# len ,find ,rfind(reverse find), capitalize, upper, lower
#isdigit(true o false / if all digit exist true else false)
#isalpha(returns ture if contains whole string w/o spaces)
#count , replace , help(str) - will help u find bunch of much more methods 

'''exercise
validate user i/p 
1.username is more than 12 char (o/p :- Enter name : olaf
Ola olaf)
2.username ought contain spaces (o/p :=Enter name : whenevr assd
2.username shouldn't contain spaces )
3.username ought contain digits (o/p:- Enter name : 123
2.username shouldn't contain spaces 
Enter name : aser123
3.Username can't contain digits)'''

username = input("Enter name : ")

if len(username) > 12 :
    print("1.Username can't be more than 12 characters")
elif not username.isalpha():
    print("3.Username can't contain digits")
elif not username.find(""):
    print("2.username shouldn't contain spaces ")
else:
    print(f"Ola {username}")
