#Python - 23/09/2025
#Reading dict from user
'''d={}
n = int(input())
for i in range(0,n,1):
    key,value = map(int,input().split())
    d[key] = value
print(d)'''
#calculate total no of seconds for a given time
'''hrs = int(input())
min =int(input())
if hrs <= 24 and min<=60:
   min_sec = min * 60
   hrs_sec = hrs * 60 * 60
print(min_sec+hrs_sec)'''
#calculate hour,minutes,seconds based on total no of seconds
sec = 10000
h = 10000//3600
min_sec = sec-h*3600
min = min_sec//60
s = min_sec - min * 60
print(h,min,s)



