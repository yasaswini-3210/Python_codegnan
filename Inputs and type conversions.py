#Python - 22/09/25
#Datatype Conversions-Convert one datatype into another datatype.This process is known as Type conversion.
#Integer to string, float, boolean
num = int(input())
print(num)
val = float(num)
print(val)
print(bool(num))
print("String type number", str(num))
#float to Integer,string,Boolean
'''val = float(input())
print("Integer conv:",int(val))
print("String conv:",str(val))
print("Boolean conv:",bool(val))'''

'''a = True + True - False
print(a)#Output:2
10 and 5 #Output: 5
True>=True>=False #Output:True
True*False#Output:0
3>2>1 #output: True'''
#string to integer,float,boolean,list,tuple,and set conversions
'''string = input()
print("Integer conv:",int(string))
print("float conv:",float(string))
print("Boolean conv:",bool(string))
print("List conv:",list(string))
print("Tuple conv:",tuple(string))
print("set conv:",set(string))'''
#list to string, tuple, set
'''list_nums = list(map(int,input().split()))
print(list_nums)
string_list = str(list_nums)
print(string_list[:3])
print("tuple conv:", tuple(list_nums))
print("Set Conv:", set(list_nums))'''

#list to dictionary
'''lst = [['a',1],['b',2],['c',3]]
print(dict(lst))'''

#Tuple to List,string, set conversion
'''t = tuple(map(int, input().split()))#input: 1 2 3 1 23
print("string conv:",str(t)[:5])
print("List conv:",list(t))
print("Set conv:",set(t))'''

''''1'+'2'+'3'#output:'123'
'1'+'2'+str(5)#output:'125'''
#set to list,string,tuple conversions
'''s = set(map(int,input().split()))#input:1 2 3 4
print("string conv:",str(s)[:5])
print("List conv:",list(s))
print("tuple conv:",tuple(s))'''




