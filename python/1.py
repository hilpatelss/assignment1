# Basic Python exercises demonstration
import time
print('+-------------------------------------+')
print('| 1.  Basic Arithmetic Operations     |')
print('+-------------------------------------+\n')
a=25
b=7
print(f'a = {a} \nb = {b}')
print(f'a+b = {a+b}')
print(f'a-b = {a-b}')
print(f'a*b = {a*b}')
print(f'a/b = {a/b}')
print(f'a//b = {a//b}')
print(f'a%b = {a%b}')
print(f'a**b = {a**b}')


print('\n+-------------------------------------+')
print('| 2. Rectangle Area Comparison        |')
print('+-------------------------------------+\n')
length1 = 12
breadth1 = 8

length2 = 15
breadth2 = 6

print(f'length1 = 12 \nbreadth1 = 8')
print(f'length1*breadth1 = {length1*breadth1}\n')
print(f'length2 = 15 \nbreadth2 = 6')
print(f'length2*breadth2 = {length1*breadth2}\n')


print('\n+-------------------------------------+')
print('| 3.Even or Odd                       |')
print('+-------------------------------------+\n')

num = 57

if(num%2):
    print('odd')
else:
    print('even')

print('\n+-------------------------------------+')
print('| 4. Swap Numbers                     |')
print('+-------------------------------------+\n')
x = 45
y = 18
x = x+y
y =x-y
print(f' y is {y}')
x = x-y
print(f' X is {x}')

print('\n+-------------------------------------+')
print('| 5. Student Eligibility              |')
print('+-------------------------------------+\n')

age = 19
percentage = 72

if(age >=17 and percentage>=60 ):
    print(' eligible for admission ')
else:
    print('not eligible for admission ')

print('\n+-------------------------------------+')
print('| 6. Largest of Three Numbers         |')
print('+-------------------------------------+\n')
a = 78
b = 92
c = 65

if (a>b and a>c):
    print(a)
elif(b>a and b>c):
    print(b)
else:
    print(c)
    
print('\n+-------------------------------------+')
print('| 7. Leap Year                        |')    
print('+-------------------------------------+\n')
year = 2028
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
   print(f"{year} is a Leap Year")
else:
   print(f"{year} is Not a Leap Year")


print('\n+-------------------------------------+')
print('| 8. Electricity Bill Discount        |')  
print('+-------------------------------------+\n')

bill = 6400
premium_customer = True

if(bill > 5000 or premium_customer == True):
    print(bill * .85)


print('\n+-------------------------------------+')
print('| 9. Voting Eligibility               |')  
print('+-------------------------------------+\n')

age = 22
citizen = True
if(age > 5000 or citizen  == True):
    print('eligible to vote.')
else:
     print('not eligible to vote.')
  
print('\n+-------------------------------------+')
print('| 10. Number Classification           |')  
print('+-------------------------------------+\n')

num = -45

if(num>0):
    print('Positive')
elif(num<0):
    print('Negative')
else:
    print('Zero')
    
print('\n+-------------------------------------+')
print('| 11. Salary Bonus                    |') 
print('+-------------------------------------+\n')

salary = 50000
experience = 6
rating = 4

if(experience > 5 and rating >= 4):
    salary*=1.2
    print(salary)
elif(experience > 3 and rating >=3):
    salary*1.1
    print(salary)
else: 
    salary*1.05
    print(salary)
    
print('\n+-------------------------------------+')
print('| 12. Login Verification              |') 
print('+-------------------------------------+\n')

username = "admin"
password = "python123"

if(username == "admin"):
    if(password == "python123"):
        print('login is successfully')
    else:
        print('wrong password')
else:
    print('wrong username')


print('\n+-------------------------------------+')
print('| 13. Triangle Checker                |') 
print('+-------------------------------------+\n')

a = 8
b = 8
c = 8

if (a + b > c and a + c > b and  b + c > a):
        print(" Right Triangle")
else:
    print(" Not a Right Triangle")

print('\n+-------------------------------------+')
print('| 14. Shopping Discount               |') 
print('+-------------------------------------+\n')

purchase = 6200
member = False

if(purchase >5000 and member ==True):
    print(f'final payable amount:{purchase*0.8}')
elif(purchase >5000 ):
    print(f'final payable amount:{purchase*0.9}')
elif(purchase >2000 ):
    print(f'final payable amount:{purchase*0.95}')
else:
    print(f'final payable amount:{purchase}')

print('\n+-------------------------------------+')
print('| 15. Divisibility Checker            |') 
print('+-------------------------------------+\n')

num = 84

if ( num%2 == 0 and num%7 == 0 ):
    print('Divisible by both 2 and 7')
else:
    if ( num%2 == 0 or num%7 == 0 ):
        if ( num%7 == 0 ):
            print('Divisible by 7')
        if ( num%2 == 0 ):
            print('Divisible by 2')
    else:
        print('Divisible by Neither')

print('\n+-------------------------------------+')
print('| 16. Bitwise Operations              |') 
print('+-------------------------------------+\n')

a = 25
b = 18

print(f'a AND b is: {a & b}')
print(f'a OR b is: {a | b}')
print(f'a XOR b is: {a ^ b}')
print(f'NOT a is: { ~a }')
print(f'a Left Shift (2): {a << 2}')
print(f'a Right Shift (1): {a >> 1}')


print('\n+-------------------------------------+')
print('| 17. Permission Checker              |') 
print('+-------------------------------------+\n')

is_admin = False
is_staff = True
subscription = True

if(is_admin):
    print('Full Access')
if(is_staff):
    print('Partial Access')
elif(subscription):
    print('Limited Access')
if not (is_admin or is_staff or subscription ):
    print('No Access')


print('\n+-------------------------------------+')
print('| 18. Loan Approval                   |')
print('+-------------------------------------+\n')

salary = 55000
credit_score = 720
existing_loan = False

if(salary>50000 and credit_score>600 and not existing_loan):
    print('loan is approved')
else:
    print('loan is rejected because :')
    if(salary<=50000):
        print('salary is less then 50000')
    if(credit_score<=600):
        print('credit score is less then 600')
    if (existing_loan):
        print('you have existing loan')

print('\n+-------------------------------------+')
print('| 19. Number Relationship Analyzer    |') 
print('+-------------------------------------+\n')

a = 36
b = 12

print('the Number Relationship is :')

if(a == b):
    print('a and b are equal')
else:
    print(f'{ f'a({a})' if a>b else f'b({b})' } number is greater')

if(a%b==0 or b%a==0):
    print(f'{ f'a({a})' if a%b==0 else f'b({b})' } multiple of { f'a ({a})' if not a%b==0 else f'b({b})' } ')

if(a%2==0 and b%2==0):
    print('both are even')
elif (a%2==1 and b%2==1):
    print('both are odd')
else:
    print('exactly one is even')

print('\n+-------------------------------------+')
print('| 20. Employee Performance Evaluation |') 
print('+-------------------------------------+\n')

# Employee Performance Evaluation

employee = "Aman"
salary = 68000
experience = 7
rating = 5
attendance = 95

# Promotion Eligibility
if experience >= 5 and rating >= 4 and attendance >= 90:
    promotion = "Eligible"
else:
    promotion = "Not Eligible"

# Bonus Percentage
if rating == 5:
    bonus_percentage = 20
elif rating == 4:
    bonus_percentage = 15
elif rating == 3:
    bonus_percentage = 10
else:
    bonus_percentage = 5

# Bonus Amount
bonus_amount = salary * bonus_percentage / 100

# Final Salary
final_salary = salary + bonus_amount

# Star Performer
if rating == 5 and attendance >= 95:
    star_performer = "Yes"
else:
    star_performer = "No"

# Output
print("Employee Name:", employee)
print("Salary: ₹", salary)
print("Experience:", experience, "Years")
print("Rating:", rating)
print("Attendance:", attendance, "%")
print()

print("Promotion Eligibility:", promotion)
print("Bonus Percentage:", bonus_percentage, "%")
print("Bonus Amount: ₹", bonus_amount)
print("Final Salary: ₹", final_salary)
print("Star Performer:", star_performer)