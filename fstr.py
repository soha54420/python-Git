# format specifiers = {value:flags) format a value based on what flags are inserted
# .(number)f = round to that many decimal places (fixed point)
# : (number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :<= left justify
# :> = right justify
# :^ center align
# :+= use a plus sign to indicate positive value
# := = place sign to leftmost position
#: = insert a space before positive numbers
# :,= comma separator

price1 = 3.1234
price2 = -981.02
price3 = 12.34

print(f"Price1 is ${price1:+,.2f}") 
print(f"Price2 is ${price2:10}")
print(f"Price3 is ${price3:<010}")
'''Price1 is $+3.12
Price2 is $   -981.02
Price3 is $12.3400000'''
