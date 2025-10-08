#Python - 20/09/2025
#Sets - Sets is a unordered collection of different datatype with unique element.
#and it is denoted with {}.
#Characteristics:
'''1)Set is unordered collection
2)set is mutable
3)it allows only unique values
4)sets are not index-based
5)set allow only hashable datatype
6)All set elements we can use as dictionary keys.'''
#operations:
'''1.Union
2.Intersection
3.Difference
4.Symmetric Difference
5.Subset
6.Superset
7.Disjoint'''
#Example set
'''s = {1,2,34,20.25,"Codegnan",(1,2,3),1,2}
print(s)'''
# emptyset creation
'''s1 = {}
s2 = set()
print(type(s1),type(s2))'''
#read set of integer from user
'''s = set(map(int,input().split()))
print(s)'''
#-union()- It returns all elements from sets.
#-Intersection() - It returns all common elements from sets
#-difference() - It returns only one set elements not other set elements.
#-symmetric difference() - It returns all non-common elements from sets.
#-issubset() - It checks current set is subset to other set or not.
#-issuperset() -It checks current set is superset to other set or not.
#-isdisjoint()- It checks all sets whether it have common elements or not.
#-add(ele)- It adds element to set if element not present in set, otherwise nothing.
#-remove(ele)- It removes the element from set if element present in set , otherwise 'KeyError'
#-discard(ele) - It removes the element if element present in set, otherwise nothing.
#-update() - It update the new_set of elements in current set.
#-pop()- It return and removes the element from the set.
#set operations
'''s1 = {1,2, "HI","HELLO"}
s2 = {"Python",'java'}
print("Union:", s1.union(s2))
print("Intersection:",s1.intersection(s2))
print("Difference:", s1.difference(s2))
print("Symmetric Difference:", s1.symmetric_difference(s2))
print("Subset:", s1.issubset(s2))
print("Superset:", s1.issuperset(s2))
print("Dis joint set: ", s1.isdisjoint(s2))'''

'''s1 = {1,2,5}
s2= {1,3,4,5}
print("Union:", s1|s2)
print("Intersection:",s1&s2)
print("Difference:", s1-s2)
print("Symmetric Difference:",s1^s2)'''
#- add()
#-remove()
#-discard()
#-update()
s1 = {1,2,3.5,65,43}
s1.add(100)
s1.add(1)
print(s1)
s1.remove(100)
print(s1)
#s1.remove(100)#Key Error
s1.discard(100)
s1.discard(2)
print(s1)
s1.update({1,2,3})
print(s1)




