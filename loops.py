#Python - 7/10/25
#sample code
'''n1,n2,n3 = map(int,input().split())
if n1%2==0:
    print("even")
else:
    print("odd")
if n2%2==0:
    print("even")
else:
    print("odd")
if n3%2==0:
    print("even")
else:
    print("odd")
note:As we see the above code we try to print three numbers in the single line by using if-else conditional statements.but if we take 100 numbers as input it's highly impossible to write the code for them.and also length of code will increase.To overcome this issue ,we use loops'''
#Control statements
#loop- it is a set of instructions.it executes multiple times again and again.This process is called as loops.
#Types of loops:
'''1.for loop
2.while loop'''
#for loop - for loop in python is used to iterate over the items in any sequence.(List tuple,string,set,dictionary or range function)
#syntax:
'''for iterator in iterable:
    #block of code
else(optional):
    #block of code'''
#range function:
'''syntax: range(start,end,stop)
ex:range(0,4,1)
   range(4)'''
#Example:
#print 1-10 numbers
'''for num in range(1,11):
    print(num,end=' ')
else:
    print('program done')'''
#even numbers between 1-100
'''for num in range(1,100):
    if num%2==0:
        print(num,end=" ")'''
#odd numbers between 1-100
'''for num in range(1,100):
    if num%2==1:
        print(num,end=" ")'''
#tables
'''n = int(input())
for i in range(1,11):
    print(f"{n} * {i} = {n*i}")'''
#to print even numbers in a list
'''lst = [2,5,6,7,8,9]
res = []
for i in range(len(lst))
    if lst[i]%2==0:
        res.append(lst[i])
print(res)'''

    


    
