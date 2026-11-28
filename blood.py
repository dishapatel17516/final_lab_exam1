name = input("enter your name")
age = int(input("enter your age"))
weight = int(input("enter your weight"))

if 18 <= age <= 50 and weight >= 80:
  eligiblity = "eligible"
else:
  eligiblity = "not eligible"

print("Name: ", name)
print("Age: ", age)
print("Weight: ", weight)
print("You are " , eligiblity , "to donate blood")
