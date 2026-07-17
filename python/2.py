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