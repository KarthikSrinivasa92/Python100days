#Type(Data Type is the issue or exception when the data mismatch
#len(123456) -> Issue solved in the type conversion below

print(len("123456"))

#Print the datatype of the variable
print(type(len("123456")))
print(type("123456"))
print(type(True))
print(type(123.12))

#Type conversion

print(int(123))

#print(int("abc")) #-> Error , cannot convert
print("Print the number of letters in your name ")
name = input("Enter your name: ")
length = len(name)
print(int(length))