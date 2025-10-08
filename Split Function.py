#Python-16/09/2025
#Split(pat) - It splits the string where the pattern is match and returns as list of substrings.
#sep.join(iterable) - It joins the list of string into single string with operator.
'''s = "The sky is blue and ocean is blue"
print(s.split())
print(s.split("blue"))
print(s.split('u'))
print(s.split('z'))'''

#join
'''l = ['The','sky','is','blue','and','ocean','is','blue']
print("@".join(l))'''

#chr() - It returns character of ASCII number
#ord() - It returns ASCII value of character
'''print(ord("A"))
print(chr(65))
print(chr(128514))'''

### String checking functions
#islower() - It returns True, when entire string is lower case
#isupper() - It returns True, when entire string is upper case
#isalpha() - It returns True, when entire string is only characters
#isalnum() - It returns True, when entire string is character or digits
#istitle() - It returns True, when entire string is title case
#isdigit() - It returns True, when entire string is digits
'''print("Codegnan".islower())
print("codegnan".islower())
print("CODEGNAN".isupper())
print("Codegnan".isalpha())
print("CodeGnan".isalnum())
print("Code123Gnan".isalnum())
print("123".isalnum())
print("Codenan".istitle())
print("1234".isdigit())
print("Yasaswini".isalnum())
print("CODEGNAN" .isalpha())'''
#Membership Operators
#in, not in
'''print("S" in "Codegnan")
print("S" not in "Codegnan")'''

#Sting Comparison
'''s1 = "abcd"
s2 = "abcde"
print(s1 == s2)
print(s1 > s2)
print(s1 < s2)
print("ABC" < 'abc')'''

#Identity Operators
'''s1 = "abcd"
s2 = "abcd"
print(id(s1), id(s2))
print(s1 == s2)
print(s1 is s2)'''

#some built in function
#len() - It returns the
'''print(len("Codegnan"))
print(min("Codegnan"))#It returns min character
print(max("Codegnan"))#It returns max character'''

#replace(ol, new) - It replaces the old_sub string with new_Substring
'''s = "Codegnan"
print(s.replace('n','z'))
print(s.replace('n', 'z',1))'''

'''List: It is a collection of different datatype elements and it is Mutable datatype.
.It is defined with Square Brackets.
#Characteristics:
1)Ordered Collection
2)Mutable Datatype
3)Heterogeneous Datatype
4)It allows Duplicate values
5)Index-based and slicing
eg:
l = [1,2,3.5,'Hi',[3,4,5]]
l[-1]=>[3,4,5]
l[-1][1]=> 4 to access 4
l[2]=>3.5-> float

List operations:
1)Concatenation: we use '+' operator
eg:
l1=[1,2,3]
l2=[4,5]
print(l1 + l2) => [1,2,3,4,5]
2)Repetition: '*' operator
eg:
l = [0]
print(l*10)=>[0,0,0,0,0,0,0,0,0,0]'''












