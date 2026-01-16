#python calculator

operator = input("Enter operator (+ - * /): ")
n1 = float(input("Enter 1st num :"))
n2 = float(input("Enter 2nd num :"))

if operator == "+" :
     result = n1+ n2
     print(round(result, 3))
elif operator == "-":
     result = n1+ n2
     print(round(result, 3))
elif operator == "*":
     result = n1+ n2
     print(round(result, 3))
elif operator == "/":
     result = n1+ n2 
     print(round(result, 3))
else:
     print(f"{operator} invalid ")
