#1)
import time
for x in range(1,100):
    print(x)
print()
time.sleep(1)
print('End of an application')
print()

#1)in list format
print(list(range(1,100)))

#1)a)
for x in range(0,100,2):
    print(x,'is Even number')
print()

#1)b)
for y in range(1,100,2):
    print(y,'is odd number')
print()

#2)
for z in range(1,30):
    if z % 3 != 0:
        print(z)
print()

a = 'apple'
i = 0
for x in range(len(a)):
    print(x,'--',a[i])
    i+=1
print()
    

#3)
a = range(0,100,5)
print(len(list(a)))
print()

#4)
print("hi")
for e in range(1,10):
    print(e,end = ' ,')
print()

   

#5)
import time
a = None
print()
print(type(a))
b = [1,3,5]
print(b)
b = None
print(type(b))
print()

#8)
n = list(range(1,20))
print('===odd numbers===')
print(n[0:20:2])
print('===even numbers===')
print('even numbers: ',n[1:20:2])
