print('+-----------------------------------------+')
print('| 1. Circle Calculations                  |')
print('+-----------------------------------------+\n')

radius = 9

print(f'Diameter is {radius*2}\nCircumference is {3.14*2*radius}\nArea is {3.14*radius*radius}')

print('\n+-----------------------------------------+')
print('| 2. Product Price Calculator             |')
print('+-----------------------------------------+\n')

price = 850
quantity = 7
gst = 18

print(f'Total price = {price*quantity}')
print(f'GST amount  = {price*quantity*gst/100}')
print(f'Final bill  = {(price*quantity*gst/100)+price}')

print('\n+-----------------------------------------+')
print('| 3. Temperature Analyzer                 |')
print('+-----------------------------------------+\n')

temperature = 8

if(temperature<10):
    print('Temperature is Freezing')
elif(temperature<25):
    print('Temperature is Cold')
elif(temperature<35):
    print('Temperature is Normal')
elif(temperature<45):
    print('Temperature is Hot')
else:
    print('Temperature is Very Hot')

print('\n+-----------------------------------------+')
print('| 4. Speed Checker                        |')
print('+-----------------------------------------+\n')


distance = 240
time = 4

print(f'speed is {distance/time} {"and its overspeeding" if (distance/time)>60 else " "}')

print('\n+-----------------------------------------+')
print('| 5. ATM Withdrawal                       |')
print('+-----------------------------------------+\n')

balance = 12000
withdraw = 3500
minimum_balance = 2000
if(balance-withdraw >0):
    print(f'withdrawal is allowed \nRemaining balance : {balance-withdraw}')
    if(balance-withdraw<minimum_balance):
        print('account falls below minimum balance ')
else:
    print(f'withdrawal is not allowed \nbalance is : {balance}')
    
print('\n+-----------------------------------------+')
print('| 6. Cricket Match Result                 |')
print('+-----------------------------------------+\n')


team_a = 278
team_b = 261
print(f'Winning team is {'Team A' if team_a>team_b else 'Team B'}\nWinning margin: {abs(team_b-team_a)}{'\nhigh margin victory'if abs(team_b-team_a)>20 else ''}')

print('\n+-----------------------------------------+')
print('| 7. Student Grade Analyzer               |')
print('+-----------------------------------------+\n')

marks = 83
attendance = 91

if(marks>80):
    print(f'Grade is A {'\neligible for scholarship'if attendance>90 else ''}')
elif(marks>70):
    print(f'Grade is B')
elif(marks>50):
    print(f'Grade is C')
elif(marks>35):
    print(f'Grade is D')
else:
    print(f'Grade is F')

print('\n+-----------------------------------------+')
print('| 8. Mobile Recharge Offer                |')
print('+-----------------------------------------+\n')

recharge = 699
first_recharge = False

if(first_recharge):
    print(f'final price {recharge*0.75}')
elif(recharge>599):
    print(f'final price {recharge*0.85}')
else:    
    print(f'final price {recharge}')


print('\n+-----------------------------------------+')
print('| 9. Password Strength Checker            |')
print('+-----------------------------------------+\n')


password = "Python@123"
length = len(password)

has_min_length = length >= 8
has_number = any(char.isdigit() for char in password)
has_uppercase = any(char.isupper() for char in password)

if has_min_length and has_number and has_uppercase:
    strength = "Strong"
else:
    strength = "Weak"

print("Password:", password)
print("Length:", length)
print("At least 8 characters:", has_min_length)
print("Contains numbers:", has_number)
print("Contains uppercase letters:", has_uppercase)
print("Password Strength:", strength)

print('\n+-----------------------------------------+')
print('| 10. Fuel Efficiency                     |')
print('+-----------------------------------------+\n')

fuel = 32
distance = 576

print(f'Milage is: {distance/fuel}km/L \n{'mileage is above 18 km/L' if (distance/fuel)>18 else 'mileage is below 18 km/L' }')

print('\n+-----------------------------------------+')
print('| 11. Bank Interest Calculator            |')
print('+-----------------------------------------+\n')

principal = 85000
rate = 7.5
years = 4

print(f'Simple Interest: {principal*rate*years/100}')
print(f'Total Amount: {(principal*rate*years/100)+principal}\n{'interest exceeds ₹20,000.'if (principal*rate*years/100) >20000 else 'interest below ₹20,000.'}')

print('\n+-----------------------------------------+')
print('| 12. Laptop Purchase                     |')
print('+-----------------------------------------+\n')

price = 76000
student = True
festival_offer = True

if student and festival_offer:
    print(f'Final Price: {price*0.85}')
elif student or festival_offer:
    if student:
        print(f'Final Price: {price*0.90}')
    if festival_offer:
        print(f'Final Price: {price*0.92}')
else:
    print(f'Final Price: {price}')

print('\n+-----------------------------------------+')
print('13. Employee Overtime                     |')
print('+-----------------------------------------+\n')

hours = 54
hourly_salary = 420
Regular_hours = 40

print(f'Regular hours: {Regular_hours}')
print(f'Overtime hours: {hours -Regular_hours}')
print(f'Overtime payment: {(hours-Regular_hours)*hourly_salary*1.5}')
print(f'Total payment: {(((hours-Regular_hours)*0.5)+hours)*hourly_salary}')


print('\n+-----------------------------------------+')
print('14. Movie Ticket Booking                  |')
print('+-----------------------------------------+\n')

age = 16
weekend = True
ticket_price = 250

if age<19:  
    final_price = ticket_price*0.7

if weekend:
    final_price *=1.1

print(f'Final Price: {round(final_price,2)}')

print('\n+-----------------------------------------+')
print('15. Number Property Checker               |')
print('+-----------------------------------------+\n')

num = 126

print('Positive Number' if num>0 else 'Nagitive Number')
print('Divisible by 2, 3, and 7' if num%2==0 and num%3==0 and num%7==0 else 'Not divisible by 2, 3, and 7')
print('A multiple of 9' if num%9 else 'Not multiple of 9')
print('Greater than 100' if num>100 else 'Not greater than 100')

print('\n+-----------------------------------------+')
print('16. Inventory Status                      |')
print('+-----------------------------------------+\n')

stock = 18
minimum_stock = 25
incoming = 20

print(f'Current shortage: {minimum_stock-stock}')
print(f'Stock after delivery: {incoming+stock}')
print('Stock is becoming sufficient' if (stock+incoming)> minimum_stock else 'Stock is not becoming sufficient')

print('\n+-----------------------------------------+')
print('17. Identity and Membership               |')
print('+-----------------------------------------+\n')

fruits = ["Apple", "Mango", "Orange", "Banana"]
fruit = "Mango"

print('Fruit is exists in the list' if fruit in fruits   else 'Fruit is not exists in the list' )
print('Grapes exists in the list' if 'Grapes' in fruits   else 'Grapes not exists in the list' )

print('\n+-----------------------------------------+')
print('18. Electricity Consumption               |')
print('+-----------------------------------------+\n')

units = 245
rate = 7.25

print(f'Total bill: {units*rate}')
print(f'Final amount: {round(units*rate*1.1,2) if units*rate > 1500 else round(units*rate)}')

print('\n+-----------------------------------------+')
print('19. Car Loan EMI Eligibility              |')
print('+-----------------------------------------+\n')

salary = 82000
age = 29
credit_score = 760
existing_loan = False

if salary>50000 and age >20 and credit_score>600 and existing_loan==False:
    print(f'Eligible for Loan {'also with premium interest rate'if credit_score > 750 else ''}')
elif not( salary>50000 and age >20 and credit_score>600 and existing_loan==False):
    print('Reason of reject')
    if salary<50000:
        print('Low salary')
    if age < 20:
        print('Low age')
    if credit_score<600:
        print('Low credit score')
    if existing_loan:
        print('Loan is existing')

print('\n+-----------------------------------------+')
print('20. Company Annual Appraisal              |')
print('+-----------------------------------------+\n')

employee = "Riya"
salary = 72000
experience = 8
rating = 4.8
projects = 11
attendance = 97

# Promotion Eligibility
promotion = experience >= 5 and rating >= 4.5 and attendance >= 90

# Bonus Percentage
if rating >= 4.8:
    bonus_percent = 20
elif rating >= 4.5:
    bonus_percent = 15
elif rating >= 4.0:
    bonus_percent = 10
else:
    bonus_percent = 5

# Bonus Amount
bonus_amount = salary * (bonus_percent / 100)

# Revised Salary
revised_salary = salary + bonus_amount

# Employee of the Year
employee_of_year = rating >= 4.8 and projects >= 10 and attendance >= 95

# Special Performance Reward
special_reward = experience >= 7 and projects >= 10 and attendance >= 95

# Output
print("Employee:", employee)
print("Promotion Eligible:", promotion)
print("Bonus %:", bonus_percent)
print("Bonus Amount:", bonus_amount)
print("Revised Salary:", revised_salary)
print("Employee of the Year:", employee_of_year)
print("Special Reward:", special_reward)