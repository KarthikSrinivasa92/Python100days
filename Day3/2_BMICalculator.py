weight = 85
height = 1.85

bmi = weight / (height ** 2)

# 🚨 Do not modify the values above
# Write your code below 👇
if bmi < 18.5 :
    print("underweight")
elif 18.5 <= bmi < 25:
    print("normal weight")
else :
    print("overweight") #check only the valid step

#Diff between if and if and if
if bmi < 18.5 :
    print("underweight")
if 18.5 <= bmi < 25 :
    print("normal weight")
if 18.5 <= bmi < 25 :
    print("overweight") #checks every step