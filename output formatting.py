#python - 24/09/2025
#output formatting
'''1.old style string function
2.modulo operator
3.Dot format
4.f-format'''
#old style output formatting - using comma
'''name = "Navya"
age = 21
print("Name is ",name, "and age is ",age+5)'''
#modulo operator output formatting
#Access specifiers
#%d - Integers
#%f - float
#%s - string
'''name = "Ravi"
age = 20
print("Name is %s and age is %d"%(name,age))'''#here, We can convert string to integer but not integer to string.If we change the position of the variables it will raise a typeerror.
#dot Format
'''name = "Ravi"
age = 20
print("Name is {} and age is {}".format(name,age))
print("Name is {} and age is {}".format(age,name))
print("Name is {1} and age is {0}".format(name,age))'''
#f-format
'''name = "Ravi"
age = 20
percentage = 95.2568
print(f"Name is {name} and age is {age} and i have {percentage}")
print(f"Name is {name} and age is {age} and i have {percentage:.2f}")
num = 10000
print(f"{num:{5}d}")
num = 1
print(f"{num:{5}d}")
print(f"{num:0{5}d}")'''

#eval() function - It evaluates the string represented expression
res = eval('52+3')
print(res)
print('52+3')
print(eval('53+3'))
'''num = eval(input())
print(type(num), num)
num = eval(input())
print(type(num), num)
num = eval(input())
print(type(num), num)'''






