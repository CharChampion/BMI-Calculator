# Write a Python program that takes height and weight as an input from the user,
# calculates BMI and, based on the value of BMI, displays the resultant category in which the user falls.


mass = int(input("Enter your weight in kg: "))
height = int(input("Enter your height in meters: "))

bmi = mass/height**2


if bmi > 25 and bmi < 29.9:
    print("You are overweight.")
elif bmi >= 30:
    print("You are obese.")
else:
    print("No need to worry.")