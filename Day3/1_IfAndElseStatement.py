print("Roller coaster")
print("You need to be more than 120cm to take the ride")
height=int(input("Enter your height in cm: "))
if height >= 120:
    print("You can enter")
else :
    print("You cannot  enter")


#Modulo Operator

ans = 10%3
print(ans)

#Check if the number is completely divisible or has a remainder
print("Check if the number is ever or odd")
number= int(input("Enter a number: "))
if number % 2 == 0:
    print("even")
else:
    print("odd")

#Nested If and else
#Check the age as well
print("Roller coaster")
print("You need to be more than 120cm to take the ride")
height=int(input("Enter your height in cm: "))
age=int(input("Enter your age "))
if height >= 120:
    if age >= 18:
        print("You can enter")
    else:
        print("You cannot  enter bcz you are under age")
else :
    print("You cannot  enter")

#Usage of elif
# give the age 18-20 -> 5$ 20-22-> 10$ and above 30$
print("Roller coaster")
print("Roller coaster")
print("You need to be more than 120cm to take the ride")
height=int(input("Enter your height in cm: "))
age=int(input("Enter your age "))
if height >= 120:
    print("You can enter")
    if 18 <= age <= 20:
        print("You can enter please pay 5$")
    elif 20 < age <= 22:
        print("You can enter please pay 10$")
    elif age > 22:
        print("You can enter please pay 30$")
else:
    print("You cannot  enter bcz you are under height")