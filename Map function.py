#Python - 17/09/2025
#map(Function,iterable) - It applies the function on each element in iterable.
'''l =input().split()
print(l)'''
#map(int, input().split())
#To read list of integers
'''l = list(map(int, input().split()))
print(l)'''

'''l = list(map(int, input().split(',')))
print(l)'''

#To read list of strings from user
'''strings = list(map (str, input().split( )))
print(strings)'''
#single element add to a list
'''l = [1,2,3,4]
ele = 10
print(l + [ele])'''                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     

#List Methods
#- append(ele) - It add element at end of the list.
#- extend(new_list) - It adds multiple new_list elements at the end of list.
#- insert(pos,ele) - It add ele at particular position in list.
'''l = [1,2,3,4]
l.append(10)
print("After Append 10: ", l)
l.extend([20,30,40])
print("After Extend operation:", l)
l.insert(1, 100)
print("After insert operation:", l)
l.insert(20, 100)
print("After insert operation:", l)'''

#element delete methods
#-remove(ele) - It removes the first occurance of element in list, otherwise 'ValueError'
#-pop(pos) - It removes element at particular position , by default it removes last element
#-clear()- It removes all elements from list

'''l = [1,2,20,10,3,4,10,20,30,40]
l.remove(10)
print("after remove operation:",l)
val = l.pop()
val2 = l.pop(2)
print(val, val2, 1)
del l [:3]
print(l)
l.clear()'''

#-index(ele) - It returns position of element , otherwise 'ValueError'
#-count(ele) - It returns the total occurence of an element
'''lst = [10,"Hi", "Codegnan", "TechMitra", 10.25, 10, 10]
ind = lst.index("Codegnan")
print(ind)
#print(lst.index(100))#ValueError
print(lst.count(10))'''
#Sort() - It sort the original list in particular order , by default ascending order
'''lst = [1,2,20,3,20,30,4,10,40]
lst.sort()
print(lst)'''
#Sort(reverse) - It sort the original list in descending order, when reverse is True
'''lst = [1,2,20,3,20,30,4,10,40]
lst.sort(reverse = True)
print(lst)'''
#sorted(iterable,reverse) - It sort the list and returns the new list
'''lst = [1,2,20,3,20,30,4,10,40]
new_list = sorted(lst)
print(lst, new_list)'''

#len(),min(),max(),sum()
'''lst = [1,2,20,3,20,30,4,10,40]
print(len(lst),min(lst),max(lst),sum(lst))'''
#combination of string and integers
'''lst = [1,2,20,'codegnan',20,30,4,10,40]
print(len(lst),min(lst),max(lst),sum(lst))#valueerror'''

#len(),min(),max(),sum()
'''lst = ['code','Codegnan', 'Python', 'java']
print(len(lst),min(lst),max(lst))'''

#identity operator
l1 = [1,2,3]
l2 = [1,2,3]
print(l1 is l2)
print(l1 == l2)












