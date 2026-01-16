 #python weight converter

weight = float(input("Enter your Weight :"))
unit = input("Kilograms or Pounds (K or L) : ")

if unit == "K": #we gotta convert k to l
    weight = weight * 2.205
    unit = "Lbs."
    print(f"Your weight is : {round(weight, 1)} {unit}")
elif unit == "L":
    weight = weight / 2.205
    unit = "Kgs."
    print(f"Your weight is : {round(weight, 1)} {unit}")
else:
    print(f" ur {unit} Invalid")


