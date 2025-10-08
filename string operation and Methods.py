#Slicing Operations
'''s = "Yasaswini"
print(s[0])
print(s[-2])
print(s[-1])
print(s[2:5])
print(s[4:])
print(s[:4])
print(s[-4:-1])
print(s[:-4:-1])
print(s[::-1])'''

'''c = "codegnan"
print(c[0])
print(c[-2])
print(c[-1])
print(c[2:5])
print(c[4:])
print(c[:4])'''

'''a ="Anshu"
print(a[::-1])'''

#empty string representation
'''s1=""
s2=str()#string function
# type()-This fuctions returns the Datatype
print(type(s1))
print(type(s2))'''

#string operations
#Concatenation by using '+' operator
'''s1="Code"
s2="Gnan"
print(s1+s2)
print(s1+" "+s2)'''

#string repetition using '*' operator
'''s1="code"
print(s1 * 3)
print(s1 * 100)'''

'''s1 = "*"
print(s1*1)
print(s1*2)
print(s1*3)
print(s1*4)
print(s1*5)'''

#string reading from user
'''s= input()
print("user entered input: ",s)'''

#String Methods:
'''Case conversion Methods:
1.lower()-entire string into lower case
2.upper()-entire string into uppercase
3.title()-first character of each word in string is upper,remaining lower case
4.capitalize()-only first character into uppercase
5.swap case()'''

s = "TechMitra"
lower_string = s.lower()
print("Lower case conv:",lower_string)
print("Upper case conv:",s.upper())
print("Title case conv:",s.title())
print("capitalize case conv:",s.capitalize())
print("Swapcase conv:",s.swapcase())

#Methods
'''-find(sub)  - It returns the substring index positions, otherwise -1
-index(sub) - It returns the sub string index positions, otherwise 'ValueError'
-count(sub) - It returns count of a substring present in the string'''

'''s = "Codegnan"
print(s.find("o"))
print(s.index("o"))
print(s.count('n'))
print(s.find("z"))
print(s.count('z'))
print(s.index("z"))'''

#strip(pat)-It removes the pattern from both side of the string, by default pat is space
#lstrip(pat)-It removes the pattern from left side of the string,by default pat is space.
#rstrip(pat)-It removes the pattern from right side of the string , by default is space.
'''s = "       Techmitra        "
print(s.strip())
print(s.lstrip())
print(s.rstrip())'''














