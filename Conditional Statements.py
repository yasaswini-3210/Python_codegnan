#Python - 25/09/2025
#Conditional statements:Another name for conditional statements is decision making statement.
#The name suggest that can make decision by using conditional statements.
'''Types of conditional statements:
1)if statement
2)if else statement
3)if-elif-else
4)Nested if
if statement:
syntax:
if condition:
    #block code
.the if block code executes when condition evaluates to true.
if - else statement:
syntax:
if condition:
    #block code
else:
    #block code
.the else block code executes when condition evaluates to false.otherwise,if block code executes.'''
#check number is zero
'''n = int(input())
if n==0:
    print('number is zero')
print('program done')'''
#total products amount
'''available_stock = int(input())
price = int(input())
req_stock = int(input())
amount = int(input())
total_amount = price*req_stock
if available_stock>=req_stock and total_amount <= amount:
    print("Remaining amount:",amount - total_amount)
else:
    print("Insufficient")'''

#check whether the number is even or odd
'''n = int(input())
if n%2==0:
    print("Number is even")
else:
    print("Number is odd")
    
n = int(input())
if n%2:
    print(f"{n}is odd")
else:
    print(f"{n}is even")'''


'''questions:
1)zero or non-zero
2)number divisible by 3 or 5
3)check number divisible by 4 or 5
4)check the number factorial by 6 or not.'''

#zero or non-zero
'''n = int(input())
if n==0:
    print("The number is zero")
else:
    print("The number is non-zero")'''

#positive or negative
'''n = int(input())
if n>0:
    print("Positive")
else:
    print("Negative")'''
#to check whether number is divisible by 3 and 5
'''num =int(input())
if num%3==0 and num%5==0:
    print("divisible by 3 and 5")
else:
    print("not divisible by 3 and 5")'''
#to check whether number is divisible by 4 or 5
'''num =int(input())
if num%4==0 or num%5==0:
    print("divisible by 4 or 5")
else:
    print("not divisible by 4 or 5")'''
#to check whether the number is factorial for 6 or not
'''num = int(input())
if num%6==0:
    print("factorial for 6")
else:
    print("not factorial for 6")'''
#To check the largest number among three numbers
'''num1 = int(input())
num2 = int(input())
num3 = int(input())
if num1>num2 and num1>num3:
    print(f"{num1} is bigger")
elif num2>num1 and num2>num3:
    print(f"{num2} is bigger")
else:
    print(f"{num3} is bigger")'''

'''n = int(input())
if n%2==0 and n>0:
    print(f"{n} is even positive")
elif n%2==1 and n>0:
    print(f"{n} is odd positive")
elif n%2==0 and n<0:
    print(f"{n} is even negative")
elif n%2==1 and n<0:
    print(f"{n} is odd negative")
else:
    print(f"{n} is zero")'''
#check whether the element is present in list or not
'''l = list(map(int,input().split()))
num = int(input())
if num in l:
    print("number is present")
else:
    print("number is not present")'''

#calculate electricity bill
units = int(input())
if units>0 and units<=100:
    print(units*1.5)
if units>100 and units<=300:
    print(units*2.5)
else:
    print(units*4)

    

    

    





    


    
    



