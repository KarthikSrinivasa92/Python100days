print("Welcome to pizza delivery")
size = input("enter the size of your pizza: S->Small , M-> Medium , L-> Large")
pepperoni = input("enter the pepperoni: Y-> Yes and N-> No")
extra_cheese = input("enter the extra cheese: Y-> Yes and N-> No")

bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 30
else:
    print("Please enter either S or M")

if pepperoni == "Y":
    bill += 10

if extra_cheese == "Y":
    bill += 20

print("Bill is", bill)

# and or not -> Logical operator
a = 5
b = 7

if a >= b and a != b:
    print("A")
elif not a >= b and a != b:
    print("B")
else:
    print("C")
