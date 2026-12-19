# Extra 9: BMI (Body Mass Index) Calculator
# Instructions:
# Ask the user to enter their weight in kilograms and height in meters using input().
# Calculate the Body Mass Index (BMI) using the given formula.
# Print the calculated BMI and the corresponding weight category.
# Explanation:
# BMI (Body Mass Index) is a value used to determine whether a person has a healthy body weight for their height.
#  It helps classify people into different weight categories such as underweight, normal weight, overweight, or obese.


weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))


def bmires(weight, height): 
    bmi = weight / (height ** 2)

    print(round(bmi))
    
    if bmi < 18.5:
        return("Underweight")
    elif bmi < 25:
        return("Normal weight")
    elif bmi < 30:
        return("Overweight")
    else:
        return("Obese")


print(bmires(weight, height))