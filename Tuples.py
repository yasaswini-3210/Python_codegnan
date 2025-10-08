#Python - 18/09/2025
'''l = list(map(int,input().split(',')))
num = int(input())
if num in l:
    print("Present")
else:
    print("Not Present")'''

#tuple:tuple is a ordered collection of different datatype elements and it is immutable.tuple defines with paranthesis().
#Characteristics:
#1)Tuple is Immutable
#2)It is Heterogeneous Datatype
#3)Index-based and Sliceable
#4)Ordered Collection
#Eg:
'''t = (1,2,3,3.5,[10,20,30],'Codegnan')'''
#Define empty tuples: empty paranthesis or by using tuple() function
#Eg:
'''t1=()
t2=tuple()'''
#Read the tuple of integers from user
'''t = tuple(map(int,input().split()))
print(t)'''
#Read the tuple of strings from user
'''s = tuple(map(str,input().split()))
print(s)'''
#Index based and sliceable
'''t = (1,2,3,[10,20,30], "Codegnan")
print(t[2],t[-2],t[-4])
print(t[-1:2:-1])
print(t[-1:2:1])
print(t[3:-4:-1])'''
#single element representation in tuple
'''t = (29)
t2 = (20,)
print(type(t),type(t2))'''
#tuple operations
#Concatenation
'''t1 = (1, 2, 3)
t2 = (4, 5, 6)
result = t1 + t2
print(result)'''
#repetition
'''t1 = (1,2,3)
t = t1*3
print(t)'''
#tuple methods
#- index(ele) - It returns index of the element, otherwise 'ValueError'
#-count(ele) - It returns total occurance of element in tuple.
'''t = (1,2,3,[10,20,30], "Codegnan")
ind = t.index(3)
count = t.count(3)
print(ind,count)'''

#builtin function
#len(),min(),max(),sum()
'''t = (1,2,3,4,5)
print(len(t),min(t),max(t),sum(t))'''
#string to tuple conversion
'''s = "Codegnan"
print(list(s))
print(tuple(s))'''

#tuple to list of conversion
t = (1,2,3,4,5)
print(list(t))

          

    




