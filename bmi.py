def bmi(weight: float, height: float) :
    if height <= 0:
          return "Invalid height"
    print("enter weight in kg and height in meter")
    BMI=weight/(height*height)
    
    if BMI < 18.5:
        print("Underweight: BMI is less than 18.5")
    elif BMI < 24.9:
        print("Healthy weight: BMI is 18.5 to 24.9")
    elif BMI < 29.9:
        print("Overweight: BMI is 25 to 29.9")
    elif BMI < 40:
        print("Obesity: BMI is 30 or more")
    else:
        print("Severe obesity: BMI is 40 or more")  
print(bmi(53 ,0))
print(bmi(70, 1.75)) 
