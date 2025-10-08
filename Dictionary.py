#Python - 19/09/2025
#difference between List and Tuple
#List:
'''1)Mutable
2)[]
3)Takes more memory space
4)Single value representation [0]'''
#Tuple:
'''1)Immutable
2)()
3)Takes less memory space
4)(0,)'''
#Dictionary:Dictionary is a ordered collection of key-value pair.and it is denoted with curly braces {}.
#Dictionary Representation-{key : value}
#Characteristics:
'''1)Mutable
2)unique key values
3)Values allow duplicates
4)only hashable datatypes(storing mechanism) acts as keys.
5)Values access by passing keys.
6)It is not index based'''
#Exam purpose: d = eval(input())
'''d = {1:"A","A":1,"Hi":"Hello",(1,2,3):(10,20,30),12.241:10.0}
print(d)'''
#example
#duplicate keys
'''d = {1:"A","A":1,"Hi":"Hello",(1,2,3):(10,20,30),12.241:10.0,1:'Z'}
print(d)'''
#Example
#List can't be used as key
'''d = {1:"A","A":1,"Hi":"Hello",[1,2,3]:(10,20,30),12.241:10.0,1:'Z'}
print(d)#Type Error:Unhashable Datatype'''
#values access by passing keys
'''d = {1:"A","A":1,"Hi":"Hello",(1,2,3):(10,20,30),12.241:10.0,1:'Z'}
#print(d[1])
#print(d["A"])
#values update
d[1]="X"
print(d[1])
#item update
d['1'] = 'x' #Adding new key and value pair
print(d['1'])
print(d)'''
#empty dictionary representation
'''d1 = {}
d2 = dict()
print(type(d1), type(d2))'''
#### Methods
'''- get(key, default) - It returns the values if key is present in dictionary, otherwise default value 
-update(dict)- It updates the dictionary with new_dictionary items.
-pop(key)- It return and removes the item , if key is present in dictionary otherwise
last 'KeyError'
-popitem() - It return and removes the last item.
-keys()- It returns the list of keys.
-values() - It returns the list values
-items() - It returns the list of tuple of key value pairs.
-clear() - It removes all items from the dict.'''
#get Method
'''d = {1:"A","A":1,"Hi":"Hello",(1,2,3):[10,20,30],12.241:10.0,1:'Z'}
print(d.get(1))
print(d.get(10))
print(d.get(10, 'Key not present'))
print(d.get(10, 0))'''
#Update Method
'''d1 = {"batch":39,"course":"PFS"}
d2 = {"course":"JFS","lang":"java"}
d1.update(d2)
print(d1)'''
#pop item
'''d = {"batch":39,"course":"PFS","lang":'Python'}
print(d.popitem())
print(d.pop('course'))
print(d)
d.clear()
print(d)'''

'''d = {"batch":39,"course":"PFS","lang":'Python'}
print(d.keys())
print(d.values())
print(d.items())'''

'''d = {"batch":39,"course":"PFS","lang":'Python'}
print(list(d.keys())[0])'''

'''t = (10,20,30,[1,2,3,4],40)
t[3].append(100)
print(t)'''














