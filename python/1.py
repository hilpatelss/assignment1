print('1.  Basic Arithmetic Operations')

a=25
b=7

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)
print('-------------------------------------')

print('2. Rectangle Area Comparison')
length1 = 12
breadth1 = 8

length2 = 15
breadth2 = 6

print(length1*breadth1)
print(length2*breadth2)
print('-------------------------------------')

print('3.Even or Odd')

num = 57

if(num%2):
    print('odd')
else:
    print('even')

print('-----------------------------------')
print('4. Swap Numbers')
x = 45
y = 18
x = x+y
y =x-y
print(f' y is {y}')
x = x-y
print(f' X is {x}')

print('-----------------------------------')
print(' 5. Student Eligibility')

age = 19
percentage = 72

if(age >=17 and percentage>=60 ):
    print(' eligible for admission ')
else:
    print('not eligible for admission ')

print('-----------------------------------')
print('6. Largest of Three Numbers')
a = 78
b = 92
c = 65

if (a>b and a>c):
    print(a)
elif(b>a and b>c):
    print(b)
else:
    print(c)
    
print('-----------------------------------')
print('7. Leap Year')    
year = 2028
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
   print(f"{year} is a Leap Year")
else:
   print(f"{year} is Not a Leap Year")


print('-----------------------------------')
print('8. Electricity Bill Discount')  

bill = 6400
premium_customer = True

if(bill > 5000 or premium_customer == True):
    print(bill * .85)


print('-----------------------------------')
print('9. Voting Eligibility')  

age = 22
citizen = True
if(age > 5000 or citizen  == True):
    print('eligible to vote.')
else:
     print('not eligible to vote.')
  
print('-----------------------------------')
print('10. Number Classification')  

num = -45

if(num>0):
    print('Positive')
elif(num<0):
    print('Negative')
else:
    print('Zero')
    
print('-----------------------------------')
print('11. Salary Bonus') 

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
    
print('-----------------------------------')
print('12. Login Verification') 


