#1)
my_dict = dict(Pid = 1001,Pname = 'Mobile_1')
print(my_dict.keys())
print(my_dict.values())
print(my_dict.items())
for a in my_dict.keys():
    print(a)
print()
for b in my_dict.values():
    print(b)
print()
for c,d in my_dict.items():
    print(a,'--',b)
print()
for e in my_dict.items():
    print(a)
print()

str1 = 'Good morning to one and all'
x = str1.split(' ')
print(x)
print()
list1 = ['Good', 'morning', 'to', 'one', 'and', 'all']
y = ' '.join(list1)
print(y)
print()

z = ['Iam','21','years','old']
print(' '.join(z))
print()

abc = [1,2,3]
xyz = bytearray(abc)
print(xyz)
xyz.extend([4,5,6])
xyz[1] = 8
print(xyz)
print(*xyz)
print()

fs1 = frozenset(abc)
fs2 = frozenset(xyz)
print(fs1)
print(fs2)
print(fs1.issubset(fs2))
fs3 = fs1.copy()
print(fs3)
print()

set1 = {1,2,3,4}
set2 = {4,5,6,7}
print(set1.pop())
set1.remove(2)
print(set1)
print()

#2)
import time
a = [1,2,3,4,5,3,2,1]
fset1 = frozenset(a)
for x in fset1:
    print(x)
print(fset1)
print()
tuple1 = tuple(a)
for y in tuple1:
    print(y)
print(tuple1)
# print(tuple1[1]=20)  tuple does not support item assignment
time.sleep(1)
print('End of an application')


#3)
import time
b = [1,2,3,2,3,1,3,4]
# set1 = set(a)
# print(set1)
w = set(b)
# print(w[1])     does not support indexing and slicing
for x in set(b):
    print(x)
print()
# c = tuple(b)
# print(c)
print(tuple(b)[1])
print()
for y in tuple(b):
    print(y)
print()
time.sleep(1)
print('End of an application')

#4)arithmetic,assignment,logical,equality,special type,chaining,ternary,bitwise

#logical operator
# a = eval(input('Enter the value:'))
# print(a)
# print(type(a))
# b= bool(input('Enter the value using input:'))
# print(b)
# print(type(b))
# print(a+b)
# print(type(a+b))
# print()

a = input('Enter the name of a:')
age = int(input('Enter the age of:'))
ph_number = input('Enter the phone number:')
if a[0]=='c' or age <= 25 or ph_number[0]=='9':
   print('Process valid')
  
else:
    print('Invalid') 

