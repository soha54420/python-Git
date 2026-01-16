unit = input("Is Temprature in Celsius or Fahrenheit (C/F) :")
temp = float(input("Enter Temprature : "))

if unit == "C":
    temp = round((9 * temp) / 5 + 32 ,1 )
    print(f" The temp in F is : {temp} F")
elif unit == "F":
    temp = round((temp - 32) * 5 / 9 , 1)
    print(f" The temp in C is : {temp} C")
else : 
    print(f"Invalid {unit} ")
