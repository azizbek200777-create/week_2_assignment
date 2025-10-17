name = input("Enter your name:")
current_weight = float(input("Enter your current weight(kg):"))
current_height = float(input("Enter your current height(m):"))
age = int(input("Enter your age(years):"))
gender = input("Enter your gender:")
activity_level =input("Activity level (1-5: 1=Sedentary, 2=Light, 3=Moderate, 4=Active, 5=Very Active):")
starting_weight = float(input("Enter your starting weight:"))
goal_weight = float(input("Enter your goal weight:"))
weeks = int(input("Weeks since you started:"))
hours_pw = int(input("How many hours do you exercise for a week:"))
bmi = current_weight/(current_height**2)
goal_bmi = goal_weight/(current_height**2)
is_male = gender.upper() == "M"
is_female = gender.upper() == "F"
bmr_male = 88.362 + (13.397 * current_weight) + (4.799 * current_height * 100) - (5.677 * age)
bmr_female = 447.593 + (9.247 * current_weight) + (3.098 * current_height * 100) - (4.330 * age)
bmr = (is_male * bmr_male) + (is_female * bmr_female)
multiplier = (activity_level==1)*1.2 + (activity_level==2)*1.375 + (activity_level==3)*1.55 + (activity_level==4)*1.725 + (activity_level==5)*1.9
tdee = bmr * multiplier
weight_lost = starting_weight - current_height
aw_loss = weight_lost/weeks
rem_weight = current_height - goal_weight
wto_goal = rem_weight/aw_loss

underweight_status = "True" if bmi < 18.5 else "False"
normal_weight = "True" if bmi >= 18.5 else "False"
overweight = "True" if bmi >= 25 and bmi < 30 else "False"
obese = "True" if bmi >= 30 else "False"

# Personal information (name, gender, age, height)
print(f"Personal information: {name}, {gender}, {age}, {current_height}" )
# Weight information:
print(f"/nWeight information: ")
print(f"Starting: {starting_weight}, Current: {current_weight}, and Goal weight: {goal_weight} ")

# Starting, current, and goal weights
# Weight lost so far
# Remaining to goal
# Current BMI with all 4 category indicators (True/False)
# Goal BMI with all 4 category indicators (True/False)
# Metabolic calculations:
# BMR (calories/day)
# Activity level and multiplier
# TDEE (calories/day)
# Progress metrics:
# Weeks since started
# Average weekly loss
# Exercise hours per week
# Estimated weeks to goal
# All health status indicators (12 True/False values)
